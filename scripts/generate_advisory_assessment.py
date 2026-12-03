#!/usr/bin/env python3
"""Generate deterministic, image-bound restricted-profile advisory evidence."""

import argparse
import base64
import hashlib
import json
import shutil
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
        f"# {image_name} / {family_name} image-advisory assessment — {review_day}",
        "",
        f"Reviewed {review_day}; assessment expires {expires_text}.",
        "",
        "## Candidate and applicability",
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
            "## Reviewed findings",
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
            "## Approval",
            "",
            "Repository owner approval: 2026-12-03. This assessment applies only to "
            "the exact Grype image identity and restricted production profile recorded "
            "in its paired evidence; it is not a general clean-scan or release claim.",
            "",
        ]
    )
    return "\n".join(lines).encode()


def generate(
    report_path,
    *,
    image_name,
    grype_image_id,
    docker_image_id,
    review_date,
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
    scan_record.parent.mkdir(parents=True, exist_ok=True)
    with report_path.open("rb") as source, scan_record.open("wb") as target:
        shutil.copyfileobj(source, target, length=1024 * 1024)
    scan_hash = file_digest(scan_record)

    grouped = defaultdict(list)
    for key in sorted(by_tuple):
        grouped[family(by_tuple[key]["artifact"])].append(by_tuple[key])

    advisories = evidence / "advisories" / image_name
    advisories.mkdir(parents=True, exist_ok=True)
    findings = []
    family_paths = {}
    family_hashes = {}
    family_stats = {}
    for family_name in sorted(grouped):
        family_matches = grouped[family_name]
        doc_path = advisories / f"{family_name}-{review_day.isoformat()}.md"
        doc_raw = rationale(image_name, family_name, family_matches, review_day.isoformat(), expires_text)
        doc_path.write_bytes(doc_raw)
        relative = f"docs/evidence/advisories/{image_name}/{doc_path.name}"
        digest = hashlib.sha256(doc_raw).hexdigest()
        family_paths[family_name] = relative
        family_hashes[family_name] = digest
        family_stats[family_name] = {
            "component_cve_tuples": len(family_matches),
            "cves": len({row["vulnerability"]["id"] for row in family_matches}),
            "source_assessment": relative,
            "source_assessment_sha256": digest,
        }
        for match in family_matches:
            vulnerability = match["vulnerability"]
            findings.append(
                {
                    "id": vulnerability["id"],
                    "severity": vulnerability["severity"],
                    "fix_state": vulnerability.get("fix", {}).get("state", ""),
                    "disposition": disposition(match),
                    "source_assessment": relative,
                    "source_assessment_sha256": digest,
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
    profile_path = evidence / f"container-candidate-profile-{image_name}-{review_day.isoformat()}.json"
    profile_path.write_text(
        json.dumps(profile, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    profile_hash = file_digest(profile_path)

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
        "candidate_profile_sha256": profile_hash,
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
    assessment_path = evidence / f"container-advisory-assessment-{image_name}-{review_day.isoformat()}.json"
    assessment_path.write_text(
        json.dumps(assessment, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(
        json.dumps(
            {
                "image": image_name,
                "assessment": str(assessment_path.relative_to(output_root)),
                "profile": str(profile_path.relative_to(output_root)),
                "scan": str(scan_record.relative_to(output_root)),
                "scan_sha256": scan_hash,
                **assessment["reviewed_components"],
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("report", type=Path)
    parser.add_argument("--image", required=True)
    parser.add_argument("--grype-image-id", required=True)
    parser.add_argument("--docker-image-id", required=True)
    parser.add_argument("--archive-sha256")
    parser.add_argument("--review-date", required=True, help="Explicit review date (YYYY-MM-DD)")
    parser.add_argument("--output-root", type=Path, default=ROOT)
    args = parser.parse_args()
    generate(
        args.report,
        image_name=args.image,
        grype_image_id=args.grype_image_id,
        docker_image_id=args.docker_image_id,
        review_date=args.review_date,
        output_root=args.output_root,
        archive_sha256=args.archive_sha256,
    )
