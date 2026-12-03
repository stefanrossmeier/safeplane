#!/usr/bin/env python3
"""Fail closed unless High/Critical image findings have current, bound dispositions."""

import argparse
import base64
import hashlib
import json
import os
import stat
from datetime import UTC, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POLICY_KEYS = (
    "distro",
    "only-fixed",
    "only-notfixed",
    "ignore-wontfix",
    "ignore",
    "exclude",
    "search",
    "match",
    "externalSources",
    "by-cve",
    "show-suppressed",
    "include-matcher-suppressions",
    "vex-documents",
    "vex-add",
    "match-upstream-kernel-headers",
)
DISPOSITIONS = {
    "not_affected_restricted_profile",
    "no_upstream_fix_accepted_restricted_profile",
}
NOT_AFFECTED_COMPONENTS = {
    ("GHSA-58pv-8j8x-9vj2", "python", "jaraco-context", "5.3.0"),
    ("GHSA-8rrh-rw8j-w5fx", "python", "wheel", "0.45.1"),
}


def canonical_digest(value):
    encoded = json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
    return hashlib.sha256(encoded).hexdigest()


def file_digest(path):
    digest = hashlib.sha256()
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    try:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode):
            raise ValueError("evidence is not a regular file")
        with os.fdopen(fd, "rb", closefd=False) as stream:
            for block in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(block)
    finally:
        os.close(fd)
    return digest.hexdigest()


def read_json(path, *, limit=32 * 1024 * 1024):
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    try:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or info.st_size > limit:
            raise ValueError("invalid evidence file")
        with os.fdopen(fd, "r", encoding="utf-8", closefd=False) as stream:
            return json.load(stream)
    finally:
        os.close(fd)


def evidence_path(root, relative):
    if not isinstance(relative, str) or not relative or Path(relative).is_absolute():
        raise ValueError("invalid evidence path")
    candidate = root
    for part in Path(relative).parts:
        if part in {"", ".", ".."}:
            raise ValueError("invalid evidence path")
        candidate = candidate / part
        if candidate.is_symlink():
            raise ValueError("symlink evidence is forbidden")
    resolved_root = root.resolve()
    resolved = candidate.resolve(strict=True)
    if not resolved.is_relative_to(resolved_root):
        raise ValueError("evidence escapes repository")
    return resolved


def instant(value):
    result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if result.tzinfo is None:
        raise ValueError("naive evidence time")
    return result


def reject(reason):
    raise SystemExit("Image advisory evidence rejected: " + reason)


def scan_identity(target):
    raw_config = base64.b64decode(target["config"], validate=True)
    config = json.loads(raw_config)
    if hashlib.sha256(raw_config).hexdigest() != target["imageID"].removeprefix("sha256:"):
        reject("image configuration digest mismatch")
    if config["architecture"] != target["architecture"] or config["os"] != target["os"]:
        reject("image platform mismatch")
    return {
        "image_id": target["imageID"],
        "manifest_digest": target["manifestDigest"],
        "architecture": target["architecture"],
        "os": target["os"],
        "runtime_identity_sha256": canonical_digest(
            {
                "architecture": config["architecture"],
                "os": config["os"],
                "rootfs_diff_ids": config["rootfs"]["diff_ids"],
                "config": config["config"],
            }
        ),
    }


def scanner_policy(configuration):
    return {key: configuration[key] for key in POLICY_KEYS}


def validate_scan(data, now):
    descriptor = data["descriptor"]
    configuration = descriptor["configuration"]
    if descriptor["name"] != "grype" or descriptor["version"] != "0.121.3":
        reject("scanner changed")
    if (
        configuration["only-fixed"] is not False
        or configuration["only-notfixed"] is not False
        or configuration["ignore-wontfix"] != ""
        or configuration["distro"] != ""
        or configuration["exclude"]
        or configuration["vex-documents"]
        or configuration["vex-add"]
    ):
        reject("raw scanner filtering is forbidden")
    header_defaults = {
        ("kernel-headers", "rpm", "kernel"),
        ("linux(-.*)?-headers-.*", "deb", "linux.*"),
        ("linux-libc-dev", "deb", "linux"),
        ("linux-kbuild-.*", "deb", "linux.*"),
    }
    for rule in configuration["ignore"]:
        package = rule["package"]
        if (
            any(rule.get(key) for key in ("namespace", "vulnerability", "fix-state", "vex-status"))
            or (
                package["name"],
                package["type"],
                package.get("upstream-name"),
            )
            not in header_defaults
            or rule["match-type"] != "exact-indirect-match"
            or rule.get("include-aliases") is not False
            or rule.get("reason") != ""
            or rule.get("vex-justification") != ""
            or any(package.get(key) for key in ("version", "language", "location"))
        ):
            reject("custom raw scanner suppression is forbidden")
    if (
        configuration["db"]["validate-by-hash-on-start"] is not True
        or configuration["db"]["validate-age"] is not True
    ):
        reject("scanner database validation disabled")
    database = descriptor["db"]["status"]
    built, scanned = instant(database["built"]), instant(descriptor["timestamp"])
    if (
        database["valid"] is not True
        or not now - timedelta(hours=48) <= built <= now + timedelta(minutes=5)
        or not now - timedelta(hours=24) <= scanned <= now + timedelta(minutes=5)
    ):
        reject("scan/database is stale or incomplete")
    for ignored in data.get("ignoredMatches", []):
        artifact = ignored["artifact"]
        rules = ignored.get("appliedIgnoreRules", [])
        if (
            artifact["name"] != "linux-libc-dev"
            or artifact["type"] != "deb"
            or len(rules) != 1
            or rules[0].get("namespace") != ""
            or rules[0].get("package", {}).get("name") != "linux-libc-dev"
            or rules[0].get("package", {}).get("type") != "deb"
            or rules[0].get("package", {}).get("upstream-name") != "linux"
            or rules[0].get("match-type") != "exact-indirect-match"
        ):
            reject("non-default scanner suppression is forbidden")
    if data.get("suppressedMatches"):
        reject("raw matches were suppressed")
    if data["source"]["type"] != "image":
        reject("scan is not an image")
    target = data["source"]["target"]
    if target["architecture"] not in {"arm64", "amd64"} or target["os"] != "linux":
        reject("unsupported image platform")
    return scan_identity(target)


def match_key(match):
    vulnerability = match["vulnerability"]
    artifact = match["artifact"]
    return (
        vulnerability["namespace"],
        artifact["type"],
        artifact["name"],
        artifact["version"],
        vulnerability["id"],
    )


def source_bytes(root, finding):
    relative = finding.get("source_assessment")
    expected_hash = finding.get("source_assessment_sha256")
    if not isinstance(relative, str) or not isinstance(expected_hash, str):
        reject("finding source binding missing")
    path = evidence_path(root, relative)
    if not relative.startswith("docs/evidence/advisories/"):
        reject("finding source outside advisories evidence")
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected_hash:
        reject("finding source hash mismatch")
    if finding["id"].encode() not in raw:
        reject("finding source rationale missing")
    return raw


def validate_dispositions(data, assessment, *, root, now, supplement=None):
    start, end = instant(assessment["reviewed_at"]), instant(assessment["expires_at"])
    if (
        assessment.get("schema_version") != 1
        or assessment.get("release_applicability_approved") is not True
        or not assessment.get("reviewed_by")
        or not start <= now < end
        or end - start > timedelta(days=30)
    ):
        reject("review is unapproved, expired or invalid")
    if assessment.get("review_date") != start.date().isoformat():
        reject("review date mismatch")

    by_key = {}
    for finding in assessment["findings"]:
        if finding.get("disposition") not in DISPOSITIONS:
            reject("unsupported or missing disposition")
        state = finding.get("fix_state")
        if finding["disposition"] == "no_upstream_fix_accepted_restricted_profile":
            if state not in {"wont-fix", "not-fixed"}:
                reject("no-upstream-fix disposition conflicts with Grype fix state")
        elif state != "fixed":
            reject("not-affected disposition requires a fixed Grype finding")
        source_bytes(root, finding)
        for component in finding["components"]:
            if finding["disposition"] == "not_affected_restricted_profile" and (
                finding["id"],
                component["type"],
                component["name"],
                component["version"],
            ) not in NOT_AFFECTED_COMPONENTS:
                reject("not-affected disposition is outside the reviewed profile")
            key = (
                component["namespace"],
                component["type"],
                component["name"],
                component["version"],
                finding["id"],
            )
            if key in by_key:
                reject("duplicate disposition")
            by_key[key] = finding

    if supplement is not None:
        extra = read_json(supplement)
        supplement_start, supplement_end = (
            instant(extra["reviewed_at"]),
            instant(extra["expires_at"]),
        )
        if (
            extra.get("schema_version") != 1
            or extra.get("release_applicability_approved") is not True
            or not extra.get("reviewed_by")
            or extra.get("base_assessment_sha256") != canonical_digest(assessment)
            or not start <= supplement_start <= now < supplement_end
            or supplement_end > end
        ):
            reject("supplement is unapproved, mismatched or expired")
        supplement_path = evidence_path(root, extra["source_assessment"])
        if (
            hashlib.sha256(supplement_path.read_bytes()).hexdigest()
            != extra["source_assessment_sha256"]
        ):
            reject("supplement source hash mismatch")
        for finding in extra["findings"]:
            if finding.get("disposition") not in DISPOSITIONS:
                reject("unsupported supplemental disposition")
            state = finding.get("fix_state")
            if finding["disposition"] == "no_upstream_fix_accepted_restricted_profile":
                if state not in {"wont-fix", "not-fixed"}:
                    reject("no-upstream-fix disposition conflicts with Grype fix state")
            elif state != "fixed":
                reject("not-affected disposition requires a fixed Grype finding")
            source_bytes(root, finding)
            for component in finding["components"]:
                if finding["disposition"] == "not_affected_restricted_profile" and (
                    finding["id"],
                    component["type"],
                    component["name"],
                    component["version"],
                ) not in NOT_AFFECTED_COMPONENTS:
                    reject("not-affected disposition is outside the reviewed profile")
                key = (
                    component["namespace"],
                    component["type"],
                    component["name"],
                    component["version"],
                    finding["id"],
                )
                if key in by_key:
                    reject("supplement is not add-only")
                by_key[key] = finding

    unresolved = set()
    high_critical = [
        match
        for match in data["matches"]
        if match["vulnerability"].get("severity") in {"High", "Critical"}
    ]
    if len(data["matches"]) != assessment.get("scan_match_count"):
        reject("raw scan match count changed")
    actual_keys = {match_key(match) for match in high_critical}
    for match in high_critical:
        key = match_key(match)
        finding = by_key.get(key)
        if finding is None:
            unresolved.add(key)
            continue
        actual_state = match["vulnerability"].get("fix", {}).get("state", "")
        actual_severity = match["vulnerability"].get("severity")
        if finding.get("fix_state") != actual_state or finding.get("severity") != actual_severity:
            reject("finding fix state or severity changed")
        if finding[
            "disposition"
        ] == "no_upstream_fix_accepted_restricted_profile" and actual_state not in {
            "wont-fix",
            "not-fixed",
        }:
            reject("fixed finding cannot use no-upstream-fix disposition")
    if unresolved:
        reject(
            "undispositioned High/Critical component/advisory: " + json.dumps(sorted(unresolved))
        )
    if actual_keys != set(by_key):
        reject("reviewed High/Critical findings differ from the raw scan")
    return high_critical, by_key


def check(
    report,
    *,
    assessment=None,
    profile=None,
    image_name=None,
    root=ROOT,
    now=None,
    supplement=None,
):
    try:
        data = read_json(report, limit=256 * 1024 * 1024)
        if not isinstance(data.get("matches"), list):
            reject("scan matches missing")
        if (assessment is None) != (profile is None):
            reject("both assessment and profile are required")
        if supplement is not None and assessment is None:
            reject("supplement requires assessment and profile")
        now = now or datetime.now(UTC)
        identity = validate_scan(data, now)
        if assessment is None:
            high_critical = [
                match
                for match in data["matches"]
                if match["vulnerability"].get("severity") in {"High", "Critical"}
            ]
            if high_critical:
                reject(f"{len(high_critical)} unresolved High/Critical matches")
            print(json.dumps({"high_critical_matches": 0, "dispositioned_tuples": 0}))
            return

        if not image_name:
            reject("requested image is required")
        assessments = read_json(assessment)
        profiles = read_json(profile)
        if image_name not in assessments["images"] or image_name not in profiles["images"]:
            reject("requested image missing from assessment or profile")
        reviewed = assessments["images"][image_name]
        expected_profile = profiles["images"][image_name]
        if (
            expected_profile.get("schema_version") != 1
            or expected_profile.get("image_name") != reviewed.get("image_name")
            or expected_profile.get("applicability_approved") is not True
            or expected_profile.get("reviewed_at") != reviewed.get("reviewed_at")
            or expected_profile.get("expires_at") != reviewed.get("expires_at")
            or expected_profile.get("docker_image_id") != reviewed.get("docker_image_id")
            or expected_profile.get("image_archive_sha256")
            != reviewed.get("image_archive_sha256")
            or expected_profile.get("image_identity") != identity
            or reviewed.get("candidate_profile_sha256") != file_digest(profile)
        ):
            reject("candidate profile does not match the reviewed assessment")
        if reviewed.get("image_name") != image_name:
            reject("assessment does not match requested image")
        if expected_profile.get("image_identity") != identity:
            reject("scan image identity differs from approved profile")
        if reviewed.get("image_identity") != identity:
            reject("scan image identity differs from assessment")
        if reviewed.get("scanner_version") != data["descriptor"]["version"]:
            reject("scanner changed")
        if reviewed.get("scanner_policy_sha256") != canonical_digest(
            scanner_policy(data["descriptor"]["configuration"])
        ):
            reject("scanner filtering changed")
        if reviewed.get("distro") != data["distro"]:
            reject("distribution changed")
        scan_record = evidence_path(root, reviewed["scan_record"])
        if not reviewed["scan_record"].startswith("docs/evidence/") or file_digest(
            scan_record
        ) != reviewed.get("scan_sha256"):
            reject("recorded scan path or hash mismatch")
        recorded_scan = read_json(scan_record, limit=256 * 1024 * 1024)
        if not isinstance(recorded_scan.get("matches"), list) or len(
            recorded_scan["matches"]
        ) != reviewed.get("scan_match_count"):
            reject("recorded scan match count mismatch")
        high_critical, dispositions = validate_dispositions(
            data, reviewed, root=root, now=now, supplement=supplement
        )
        tuple_count = len({match_key(match) for match in high_critical})
        print(
            json.dumps(
                {
                    "high_critical_matches": len(high_critical),
                    "high_critical_cves": len(
                        {match["vulnerability"]["id"] for match in high_critical}
                    ),
                    "high_critical_tuples": tuple_count,
                    "dispositioned_tuples": tuple_count,
                    "approved_findings": len(dispositions),
                    "image": reviewed["image_name"],
                    "general_clean_scan_claim": False,
                },
                sort_keys=True,
            )
        )
    except (OSError, ValueError, KeyError, TypeError, OverflowError, json.JSONDecodeError):
        reject("missing or invalid evidence")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("report", type=Path)
    parser.add_argument("--assessment", type=Path)
    parser.add_argument("--profile", type=Path)
    parser.add_argument("--supplement", type=Path)
    parser.add_argument("--image")
    args = parser.parse_args()
    check(
        args.report,
        assessment=args.assessment,
        profile=args.profile,
        image_name=args.image,
        supplement=args.supplement,
    )
