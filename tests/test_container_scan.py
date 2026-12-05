"""Regressions for raw scan identity, freshness, filtering and fix-state policy."""

import copy
import runpy
from datetime import UTC, datetime
from pathlib import Path

import pytest

review = runpy.run_path(
    str(Path(__file__).resolve().parents[1] / "scripts/check_container_scan.py")
)["review"]
NOW = datetime(2026, 12, 5, 12, tzinfo=UTC)
IMAGE = "sha256:" + "a" * 64


def scan(state="not-fixed", versions=None):
    return {
        "descriptor": {
            "name": "grype",
            "version": "0.121.3",
            "timestamp": NOW.isoformat(),
            "db": {"status": {"valid": True, "built": NOW.isoformat()}},
            "configuration": {
                "only-fixed": False,
                "only-notfixed": False,
                "ignore-wontfix": "",
                "distro": "",
                "exclude": [],
                "ignore": [],
                "vex-documents": [],
                "vex-add": [],
                "db": {"validate-age": True, "validate-by-hash-on-start": True},
            },
        },
        "distro": {"name": "debian", "version": "13"},
        "source": {"type": "image", "target": {"imageID": IMAGE}},
        "matches": [
            {
                "artifact": {"name": "fixture", "version": "1"},
                "vulnerability": {
                    "id": "CVE-2099-0001",
                    "namespace": "fixture",
                    "severity": "High",
                    "fix": {"state": state, "versions": versions or []},
                },
            }
        ],
    }


def test_unfixed_findings_stay_visible_and_default_stays_strict():
    data = scan()
    assert review(data, IMAGE, now=NOW)["blocking_matches"]
    result = review(data, IMAGE, policy="fixable", now=NOW)
    assert not result["blocking_matches"]
    assert result["unfixed_high_critical"][0]["id"] == "CVE-2099-0001"
    assert not result["clean_image_claim"]


@pytest.mark.parametrize(
    ("state", "versions"),
    [("fixed", ["2"]), ("unknown", []), ("wont-fix", ["2"]), ("not-fixed", ["2"])],
)
def test_new_fix_or_uncertainty_blocks_even_with_fixable_policy(state, versions):
    assert review(scan(state, versions), IMAGE, policy="fixable", now=NOW)[
        "blocking_matches"
    ]


@pytest.mark.parametrize(
    "change", ["filtered", "stale", "wrong-image", "missing-matches", "invalid-db"]
)
def test_invalid_or_incomplete_scans_never_pass(change):
    data = copy.deepcopy(scan())
    if change == "filtered":
        data["descriptor"]["configuration"]["only-fixed"] = True
    elif change == "stale":
        data["descriptor"]["db"]["status"]["built"] = "2026-01-01T00:00:00Z"
    elif change == "wrong-image":
        data["source"]["target"]["imageID"] = "sha256:other"
    elif change == "missing-matches":
        del data["matches"]
    else:
        data["descriptor"]["db"]["status"]["valid"] = False
    with pytest.raises((ValueError, KeyError)):
        review(data, IMAGE, policy="fixable", now=NOW)
