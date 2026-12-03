import base64
import hashlib
import json
import runpy
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
CHECKER = runpy.run_path(str(ROOT / "scripts/check_image_advisories.py"))


def build_evidence(
    tmp_path,
    *,
    state="wont-fix",
    disposition="no_upstream_fix_accepted_restricted_profile",
    package_type="deb",
    package_name="curl",
    package_version="8.14.1",
    cve="CVE-2099-0001",
):
    config = {
        "architecture": "amd64",
        "os": "linux",
        "rootfs": {"diff_ids": ["sha256:" + "1" * 64]},
        "config": {"User": "10001"},
    }
    config_raw = json.dumps(config, separators=(",", ":")).encode()
    target = {
        "config": base64.b64encode(config_raw).decode(),
        "imageID": "sha256:" + hashlib.sha256(config_raw).hexdigest(),
        "manifestDigest": "sha256:" + "2" * 64,
        "architecture": "amd64",
        "os": "linux",
    }
    policy = {
        "distro": "",
        "only-fixed": False,
        "only-notfixed": False,
        "ignore-wontfix": "",
        "ignore": [],
        "exclude": [],
        "search": {},
        "match": {},
        "externalSources": {},
        "by-cve": False,
        "show-suppressed": False,
        "include-matcher-suppressions": False,
        "vex-documents": [],
        "vex-add": [],
        "match-upstream-kernel-headers": False,
        "db": {"validate-by-hash-on-start": True, "validate-age": True},
    }
    now = datetime(2026, 12, 3, 12, tzinfo=UTC)
    scan = {
        "descriptor": {
            "name": "grype",
            "version": "0.121.3",
            "timestamp": now.isoformat(),
            "configuration": policy,
            "db": {"status": {"valid": True, "built": now.isoformat()}},
        },
        "distro": {"name": "debian", "version": "13.8", "idLike": []},
        "ignoredMatches": [],
        "source": {"type": "image", "target": target},
        "matches": [
            {
                "artifact": {
                    "type": package_type,
                    "name": package_name,
                    "version": package_version,
                },
                "vulnerability": {
                    "namespace": "debian:distro:debian:13",
                    "id": cve,
                    "severity": "High",
                    "fix": {"state": state},
                },
            }
        ],
    }
    evidence_dir = tmp_path / "docs/evidence"
    evidence_dir.mkdir(parents=True)
    report_path = evidence_dir / "grype.json"
    report_path.write_text(json.dumps(scan))
    identity = CHECKER["scan_identity"](target)
    rationale_path = evidence_dir / "advisories/family.md"
    rationale_path.parent.mkdir(parents=True)
    rationale_path.write_text(f"Rationale for {cve}\n")
    findings = []
    if disposition is not None:
        findings.append(
            {
                "id": cve,
                "severity": "High",
                "fix_state": state,
                "disposition": disposition,
                "source_assessment": "docs/evidence/advisories/family.md",
                "source_assessment_sha256": hashlib.sha256(
                    rationale_path.read_bytes()
                ).hexdigest(),
                "components": [
                    {
                        "namespace": "debian:distro:debian:13",
                        "type": package_type,
                        "name": package_name,
                        "version": package_version,
                    }
                ],
            }
        )
    profile = {
        "schema_version": 1,
        "image_name": "test-image",
        "image_identity": identity,
        "applicability_approved": True,
        "reviewed_at": now.isoformat(),
        "expires_at": (now + timedelta(days=30)).isoformat(),
        "docker_image_id": "sha256:" + "3" * 64,
        "image_archive_sha256": None,
    }
    profile_path = tmp_path / "profile.json"
    profile_path.write_text(json.dumps({"images": {"test-image": profile}}))
    assessment = {
        "schema_version": 1,
        "image_name": "test-image",
        "release_applicability_approved": True,
        "reviewed_by": "owner",
        "review_date": "2026-12-03",
        "reviewed_at": now.isoformat(),
        "expires_at": (now + timedelta(days=30)).isoformat(),
        "scanner_version": "0.121.3",
        "scanner_policy_sha256": CHECKER["canonical_digest"](
            CHECKER["scanner_policy"](policy)
        ),
        "distro": scan["distro"],
        "scan_record": "docs/evidence/grype.json",
        "scan_sha256": hashlib.sha256(report_path.read_bytes()).hexdigest(),
        "scan_match_count": len(scan["matches"]),
        "image_identity": identity,
        "docker_image_id": "sha256:" + "3" * 64,
        "image_archive_sha256": None,
        "candidate_profile_sha256": hashlib.sha256(profile_path.read_bytes()).hexdigest(),
        "findings": findings,
    }
    assessment_path = tmp_path / "assessment.json"
    assessment_path.write_text(json.dumps({"images": {"test-image": assessment}}))
    return report_path, assessment_path, profile_path, assessment, now, rationale_path


def run_check(report, assessment, profile, now):
    return CHECKER["check"](
        report,
        assessment=assessment,
        profile=profile,
        image_name="test-image",
        root=assessment.parent,
        now=now,
    )


@pytest.mark.parametrize(
    ("state", "disposition"),
    [
        ("not-fixed", "no_upstream_fix_accepted_restricted_profile"),
        ("fixed", "not_affected_restricted_profile"),
    ],
)
def test_compatible_dispositions_are_accepted(
    tmp_path, state, disposition, capsys
):
    report, assessment, profile, _, now, _ = build_evidence(
        tmp_path,
        state=state,
        disposition=disposition,
        package_type="python" if state == "fixed" else "deb",
        package_name="wheel" if state == "fixed" else "curl",
        package_version="0.45.1" if state == "fixed" else "8.14.1",
        cve="GHSA-8rrh-rw8j-w5fx" if state == "fixed" else "CVE-2099-0001",
    )
    run_check(report, assessment, profile, now)
    assert '"high_critical_tuples": 1' in capsys.readouterr().out


def test_fixed_finding_cannot_use_no_upstream_fix_disposition(tmp_path):
    report, assessment, profile, _, now, _ = build_evidence(
        tmp_path,
        state="fixed",
        disposition="no_upstream_fix_accepted_restricted_profile",
    )
    with pytest.raises(SystemExit, match="no-upstream-fix"):
        run_check(report, assessment, profile, now)


def test_not_affected_disposition_requires_restricted_fixed_path(tmp_path):
    report, assessment, profile, _, now, _ = build_evidence(
        tmp_path, disposition="not_affected_restricted_profile"
    )
    with pytest.raises(SystemExit, match="requires a fixed"):
        run_check(report, assessment, profile, now)


def test_undispositioned_cve_is_rejected(tmp_path):
    report, assessment, profile, _, now, _ = build_evidence(
        tmp_path, disposition=None
    )
    with pytest.raises(SystemExit, match="undispositioned"):
        run_check(report, assessment, profile, now)


def test_candidate_profile_identity_must_match_scanned_image(tmp_path):
    report, assessment_path, profile_path, _, now, _ = build_evidence(tmp_path)
    profiles = json.loads(profile_path.read_text())
    profile = profiles["images"]["test-image"]
    profile["image_identity"]["image_id"] = "sha256:" + "3" * 64
    profile_path.write_text(json.dumps(profiles))

    with pytest.raises(SystemExit, match="candidate profile"):
        run_check(report, assessment_path, profile_path, now)


def test_expired_assessment_is_rejected(tmp_path):
    report, assessment_path, profile_path, assessment, now, _ = build_evidence(tmp_path)
    expired_at = (now - timedelta(seconds=1)).isoformat()
    assessment["expires_at"] = expired_at
    profiles = json.loads(profile_path.read_text())
    profile = profiles["images"]["test-image"]
    profile["expires_at"] = expired_at
    profile_path.write_text(json.dumps(profiles))
    assessment["candidate_profile_sha256"] = hashlib.sha256(
        profile_path.read_bytes()
    ).hexdigest()
    assessment_path.write_text(json.dumps({"images": {"test-image": assessment}}))
    with pytest.raises(SystemExit, match="expired"):
        run_check(report, assessment_path, profile_path, now)


def test_tampered_source_doc_hash_is_rejected(tmp_path):
    report, assessment, profile, _, now, source_path = build_evidence(tmp_path)
    source_path.write_text("changed rationale")
    with pytest.raises(SystemExit, match="source hash mismatch"):
        run_check(report, assessment, profile, now)


def test_tampered_recorded_scan_hash_is_rejected(tmp_path):
    report, assessment_path, profile, assessment, now, _ = build_evidence(tmp_path)
    assessment["scan_sha256"] = "0" * 64
    assessment_path.write_text(json.dumps({"images": {"test-image": assessment}}))
    with pytest.raises(SystemExit, match="recorded scan path or hash mismatch"):
        run_check(report, assessment_path, profile, now)


def test_dropped_finding_is_rejected(tmp_path):
    report, assessment_path, profile, assessment, now, _ = build_evidence(tmp_path)
    assessment["findings"] = []
    assessment_path.write_text(json.dumps({"images": {"test-image": assessment}}))
    with pytest.raises(SystemExit, match="undispositioned"):
        run_check(report, assessment_path, profile, now)


def test_requested_image_must_match_assessment(tmp_path):
    report, assessment_path, profile, _, now, _ = build_evidence(tmp_path)
    with pytest.raises(SystemExit, match="requested image"):
        CHECKER["check"](
            report,
            assessment=assessment_path,
            profile=profile,
            image_name="different-image",
            root=tmp_path,
            now=now,
        )


@pytest.mark.parametrize("missing", ["assessment", "profile"])
def test_missing_image_entry_is_rejected(tmp_path, missing):
    report, assessment_path, profile_path, _, now, _ = build_evidence(tmp_path)
    path = assessment_path if missing == "assessment" else profile_path
    path.write_text(json.dumps({"images": {}}))
    with pytest.raises(SystemExit, match="requested image missing"):
        run_check(report, assessment_path, profile_path, now)


def test_image_selection_is_required(tmp_path):
    report, assessment, profile, _, now, _ = build_evidence(tmp_path)
    with pytest.raises(SystemExit, match="requested image is required"):
        CHECKER["check"](report, assessment=assessment, profile=profile, root=tmp_path, now=now)


def test_recorded_scan_count_is_checked_independently(tmp_path):
    report, assessment_path, profile, assessment, now, _ = build_evidence(tmp_path)
    assessment["scan_match_count"] = 0
    assessment_path.write_text(json.dumps({"images": {"test-image": assessment}}))
    with pytest.raises(SystemExit, match="recorded scan match count mismatch"):
        run_check(report, assessment_path, profile, now)
