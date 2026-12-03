#!/usr/bin/env python3
"""Generate deterministic, image-bound restricted-profile advisory evidence."""

import argparse
import base64
import hashlib
import json
from collections import defaultdict
from datetime import UTC, date, datetime, time, timedelta
from pathlib import Path

from check_image_advisories import ROOT, canonical_digest, file_digest, scan_identity, scanner_policy

NOT_AFFECTED_COMPONENTS = {
    ("GHSA-58pv-8j8x-9vj2", "python", "jaraco-context", "5.3.0"),
    ("GHSA-8rrh-rw8j-w5fx", "python", "wheel", "0.45.1"),
}
SERVICE_ROLES = {
    "harness": "Safeplane harness",
    "model-gateway": "model gateway",
    "web-research-agent": "web research agent",
    "telegram": "Telegram connector",
    "cli": "CLI connector",
    "scheduler": "scheduler",
    "calendar-task": "calendar-task MCP server",
    "notification-task": "notification-task MCP server",
    "web-research-gateway": "web research gateway",
}
# Recorded Docker IDs are independent of Grype's image IDs and cannot be inferred.
DOCKER_IMAGE_IDS = {
    "calendar-task": "4294e8c0cd3f87d2b18a36273d3f187992d31eb9792503fa1ea9ee2fff24a075",
    "cli": "98480113eb252dcb1fc73f3561740b20e47aef84012b49ce4806b5034e9de59c",
    "harness": "640a567234ab9d9cf0a20e9f6dbd2321d7b09136431e4064538f310b7f193274",
    "model-gateway": "ae1155c5be09ded79e364a995fcbc8e0c923f694d3af66340a66b17f0c429bdd",
    "notification-task": "4cf3724e4a1fe9d0b2249be7ab4c3f6e2f70567b83533f7c937166c2d474e926",
    "scheduler": "e2c035993d67e0889043eacbe41fb99177adc8193473cd464c0fa45c23641bbd",
    "telegram": "71e37a2adb748aa0345824b722d4c4e5399739b4091219078c7e3261cf923d24",
    "web-research-agent": "a252b5edf14b5e624643017934e13c34bc87e931f521a380a2d39f2fdf05f317",
    "web-research-gateway": "77e08a2cb6d2587db404fbbabfc718b5f98f654208d35c5425f026254c725d3b",
}
UTIL_LINUX_PACKAGES = {
    "bsdutils",
    "libblkid1",
    "liblastlog2-2",
    "libmount1",
    "libsmartcols1",
    "libuuid1",
    "login",
    "mount",
    "util-linux",
}


def family(artifact):
    name = artifact["name"].lower()
    package_type = artifact["type"].lower()
    if package_type == "python":
        return "python-packaging"
    if name in {"curl", "libcurl3t64-gnutls"} or name.startswith("libcurl"):
        return "curl"
    if name in {"openssl", "openssl-provider-legacy", "libssl3t64"} or name.startswith("libssl"):
        return "openssl"
    if name in UTIL_LINUX_PACKAGES:
        return "util-linux"
    if name in {"gcc-14-base", "libgcc-s1", "libstdc++6"}:
        return "compiler-runtime"
    if name in {"libacl1"}:
        return "acl"
    if name in {"libc-bin", "libc6"}:
        return "glibc"
    if name == "libexpat1":
        return "expat"
    if name == "libsqlite3-0":
        return "sqlite"
    if name.startswith(("libgssapi-krb5", "libk5crypto", "libkrb5")):
        return "kerberos"
    if name in {"libperl5.40", "perl", "perl-base", "perl-modules-5.40"}:
        return "perl"
    if name.startswith("libsasl2"):
        return "sasl"
    if name in {"libncursesw6", "libtinfo6", "ncurses-base", "ncurses-bin"}:
        return "ncurses"
    if name in {"git", "git-man"}:
        return "git"
    return "debian-base"


def component(match):
    artifact = match["artifact"]
    vulnerability = match["vulnerability"]
    return {
        "namespace": vulnerability["namespace"],
        "type": artifact["type"],
        "name": artifact["name"],
        "version": artifact["version"],
    }


def disposition(match):
    vulnerability = match["vulnerability"]
    state = vulnerability.get("fix", {}).get("state", "")
    if state in {"wont-fix", "not-fixed"}:
        return "no_upstream_fix_accepted_restricted_profile"
    if state == "fixed" and (
        vulnerability["id"],
        match["artifact"]["type"],
        match["artifact"]["name"],
        match["artifact"]["version"],
    ) in NOT_AFFECTED_COMPONENTS:
        return "not_affected_restricted_profile"
    raise ValueError(f"no approved disposition for {vulnerability['id']} ({state})")


def rationale(image_name, family_name, records, review_day, expires_text):
    cves = defaultdict(list)
    for record in records:
        cves[record["vulnerability"]["id"]].append(record)
    lines = [
        f"### {image_name}",
        "",
        f"Reviewed {review_day}; assessment expires {expires_text}.",
        "",
        "#### Candidate and applicability",
        "",
        f"This is the {SERVICE_ROLES[image_name]}: a plain Python service built on a "
        "digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT "
        "upgrade layer. The production process does not compile C code or run an "
        "interactive shell.",
        "",
    ]
    if family_name == "python-packaging":
        lines.extend(
            [
                "The fixed-state findings are for the Python packaging helpers "
                "`jaraco-context` and `wheel`. Their affected helper operations are "
                "used for building or installing distributions, not by this service's "
                "production Python process. The restricted-profile exception is limited "
                "to the exact fixed-state component/CVE tuples below; if runtime "
                "package-building or installation is introduced, this assessment must "
                "be revisited.",
                "",
            ]
        )
    else:
        lines.extend(
            [
                f"The listed `{family_name}` packages are Debian 13.8 base-image "
                "packages. Grype reports `wont-fix` or `not-fixed`, with no fixed "
                "version available in this scan. The repository owner accepts these "
                "specific residual findings through the assessment expiry. This is not "
                "a claim that the package is unreachable: core libraries such as "
                "`libc` and `util-linux` may be linked or used by the process.",
                "",
            ]
        )
    lines.extend(
        [
            "#### Reviewed findings",
            "",
            "| Advisory | Severity | Grype fix state | Components | Disposition |",
            "| --- | --- | --- | --- | --- |",
        ]
    )
    for cve in sorted(cves):
        matching = cves[cve]
        severities = sorted({row["vulnerability"]["severity"] for row in matching})
        states = sorted(
            {row["vulnerability"].get("fix", {}).get("state", "unknown") for row in matching}
        )
        components = sorted(
            {
                f"{row['artifact']['name']}@{row['artifact']['version']} "
                f"({row['artifact']['type']})"
                for row in matching
            }
        )
        dispositions = sorted({disposition(row) for row in matching})
        lines.append(
            f"| {cve} | {', '.join(severities)} | {', '.join(states)} | "
            f"{'; '.join(components)} | {', '.join(dispositions)} |"
        )
    lines.extend(
        [
            "",
            "#### Approval",
            "",
            "Repository owner approval: 2026-12-03. This assessment applies only to "
            "the exact Grype image identity and restricted production profile recorded "
            "in its paired evidence; it is not a general clean-scan or release claim.",
            "",
        ]
    )
    return "\n".join(lines).encode()


def generate_one(
    report_path,
    *,
    image_name,
    grype_image_id,
    docker_image_id,
    review_date,
    rationale_path,
    rationale_hash,
    output_root=ROOT,
    archive_sha256=None,
):
    if image_name not in SERVICE_ROLES:
        raise ValueError("unsupported image name")
    if len(docker_image_id) != 71 or not docker_image_id.startswith("sha256:"):
        raise ValueError("docker image ID must be a sha256 digest")
    if archive_sha256 is not None and (
        len(archive_sha256) != 64 or any(c not in "0123456789abcdef" for c in archive_sha256)
    ):
        raise ValueError("archive sha256 must be 64 lowercase hex characters")
    output_root = output_root.resolve()
    data = json.loads(report_path.read_text(encoding="utf-8"))
    identity = scan_identity(data["source"]["target"])
    if identity["image_id"] != grype_image_id:
        raise ValueError("provided Grype image ID does not match the scan")

    matches = [
        match
        for match in data["matches"]
        if match["vulnerability"].get("severity") in {"High", "Critical"}
    ]
    by_tuple = {}
    for match in matches:
        key = (
            match["vulnerability"]["namespace"],
            match["artifact"]["type"],
            match["artifact"]["name"],
            match["artifact"]["version"],
            match["vulnerability"]["id"],
        )
        prior = by_tuple.get(key)
        if prior is not None and (
            prior["vulnerability"]["severity"] != match["vulnerability"]["severity"]
            or prior["vulnerability"].get("fix", {}).get("state", "")
            != match["vulnerability"].get("fix", {}).get("state", "")
        ):
            raise ValueError("duplicate component/CVE tuple has conflicting Grype metadata")
        by_tuple[key] = match
        disposition(match)

    review_day = date.fromisoformat(review_date)
    reviewed_at = datetime.combine(review_day, time.min, UTC)
    expires_at = reviewed_at + timedelta(days=30)
    expires_text = expires_at.isoformat()
    evidence = output_root / "docs/evidence"
    scan_record = evidence / "scans" / f"{image_name}-{review_day.isoformat()}.json"
    if report_path.resolve() != scan_record.resolve():
        raise ValueError("report must be the recorded scan")
    scan_hash = file_digest(scan_record)

    grouped = defaultdict(list)
    for key in sorted(by_tuple):
        grouped[family(by_tuple[key]["artifact"])].append(by_tuple[key])

    findings = []
    family_stats = {}
    for family_name in sorted(grouped):
        family_matches = grouped[family_name]
        family_stats[family_name] = {
            "component_cve_tuples": len(family_matches),
            "cves": len({row["vulnerability"]["id"] for row in family_matches}),
            "source_assessment": rationale_path,
            "source_assessment_sha256": rationale_hash,
        }
        for match in family_matches:
            vulnerability = match["vulnerability"]
            findings.append(
                {
                    "id": vulnerability["id"],
                    "severity": vulnerability["severity"],
                    "fix_state": vulnerability.get("fix", {}).get("state", ""),
                    "disposition": disposition(match),
                    "source_assessment": rationale_path,
                    "source_assessment_sha256": rationale_hash,
                    "components": [component(match)],
                }
            )

    config_bytes = base64.b64decode(data["source"]["target"]["config"], validate=True)
    profile = {
        "schema_version": 1,
        "image_name": image_name,
        "service_profile": "plain-python-production-service",
        "service_role": SERVICE_ROLES[image_name],
        "applicability_approved": True,
        "reviewed_at": reviewed_at.isoformat(),
        "expires_at": expires_text,
        "distro": f"{data['distro']['name']} {data['distro']['version']}",
        "image_identity": identity,
        "docker_image_id": docker_image_id,
        "image_archive_sha256": archive_sha256,
        "runtime_constraints": [
            "does not compile C code in production",
            "does not run interactive shells in production",
            "Debian base-image packages with no fixed version are not asserted unreachable",
        ],
        "limitations": (
            ["Docker archive SHA-256 was not provided; it is not inferred from either image ID."]
            if archive_sha256 is None
            else []
        ),
    }
    fix_states = defaultdict(int)
    for match in matches:
        fix_states[match["vulnerability"].get("fix", {}).get("state", "") or "unknown"] += 1
    assessment = {
        "schema_version": 1,
        "image_name": image_name,
        "release_applicability_approved": True,
        "reviewed_by": "Repository owner approval 2026-12-03",
        "review_date": review_day.isoformat(),
        "reviewed_at": reviewed_at.isoformat(),
        "expires_at": expires_text,
        "scanner_version": data["descriptor"]["version"],
        "scanner_policy_sha256": canonical_digest(scanner_policy(data["descriptor"]["configuration"])),
        "distro": data["distro"],
        "scan_record": f"docs/evidence/scans/{scan_record.name}",
        "scan_sha256": scan_hash,
        "scan_match_count": len(data["matches"]),
        "image_identity": identity,
        "docker_image_id": docker_image_id,
        "image_archive_sha256": archive_sha256,
        "image_config_sha256": hashlib.sha256(config_bytes).hexdigest(),
        "reviewed_components": {
            "high_critical_matches": len(matches),
            "high_critical_tuples": len(by_tuple),
            "high_critical_cves": len({row["vulnerability"]["id"] for row in matches}),
            "high_critical_fix_states": dict(sorted(fix_states.items())),
            "families": family_stats,
        },
        "findings": sorted(
            findings,
            key=lambda finding: (
                finding["id"],
                finding["components"][0]["namespace"],
                finding["components"][0]["type"],
                finding["components"][0]["name"],
                finding["components"][0]["version"],
            ),
        ),
    }
    return assessment, profile


def generate(review_date, output_root=ROOT):
    if review_date != "2026-12-03":
        raise ValueError("the recorded owner approval and Docker IDs apply only to 2026-12-03")
    review_day = date.fromisoformat(review_date)
    expires_text = (datetime.combine(review_day, time.min, UTC) + timedelta(days=30)).isoformat()
    evidence = output_root.resolve() / "docs/evidence"
    grouped = defaultdict(lambda: defaultdict(list))
    for image_name in sorted(SERVICE_ROLES):
        scan = json.loads((evidence / "scans" / f"{image_name}-{review_date}.json").read_text())
        unique = {}
        for match in scan["matches"]:
            if match["vulnerability"].get("severity") in {"High", "Critical"}:
                key = (
                    match["vulnerability"]["namespace"], match["artifact"]["type"],
                    match["artifact"]["name"], match["artifact"]["version"],
                    match["vulnerability"]["id"],
                )
                unique[key] = match
        for key in sorted(unique):
            match = unique[key]
            grouped[family(match["artifact"])][image_name].append(match)
    relative = f"docs/evidence/advisories/image-advisory-rationale-{review_date}.md"
    doc = [f"# Image advisory rationale — {review_date}", ""]
    for family_name in sorted(grouped):
        doc.extend([f"## {family_name}", ""])
        for image_name in sorted(grouped[family_name]):
            doc.append(rationale(image_name, family_name, grouped[family_name][image_name],
                                 review_date, expires_text).decode())
    raw = "\n".join(doc).encode()
    doc_path = output_root / relative
    doc_path.parent.mkdir(parents=True, exist_ok=True)
    doc_path.write_bytes(raw)
    digest = hashlib.sha256(raw).hexdigest()
    assessments, profiles = {}, {}
    for image_name in sorted(SERVICE_ROLES):
        scan_path = evidence / "scans" / f"{image_name}-{review_date}.json"
        data = json.loads(scan_path.read_text())
        assessment, profile = generate_one(
            scan_path, image_name=image_name,
            grype_image_id=data["source"]["target"]["imageID"],
            docker_image_id="sha256:" + DOCKER_IMAGE_IDS[image_name],
            review_date=review_date, output_root=output_root,
            rationale_path=relative, rationale_hash=digest,
        )
        assessments[image_name], profiles[image_name] = assessment, profile
    profile_path = evidence / f"container-candidate-profile-{review_date}.json"
    profile_path.write_text(json.dumps({"images": profiles}, indent=2, sort_keys=True,
                                       ensure_ascii=False) + "\n", encoding="utf-8")
    profile_hash = file_digest(profile_path)
    for assessment in assessments.values():
        assessment["candidate_profile_sha256"] = profile_hash
    assessment_path = evidence / f"container-advisory-assessment-{review_date}.json"
    assessment_path.write_text(json.dumps({"images": assessments}, indent=2, sort_keys=True,
                                          ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Generated {assessment_path}, {profile_path}, {doc_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--review-date", required=True, help="Explicit review date (YYYY-MM-DD)")
    parser.add_argument("--output-root", type=Path, default=ROOT)
    args = parser.parse_args()
    generate(
        review_date=args.review_date,
        output_root=args.output_root,
    )
