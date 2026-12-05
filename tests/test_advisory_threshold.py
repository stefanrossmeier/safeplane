"""Lower findings stay visible; uncertainty and installation hazards still block."""

import copy
import runpy
from pathlib import Path

ROOT = (
    Path(__file__).resolve().parents[2]
    if Path(__file__).parent.name == "offline"
    else Path(__file__).resolve().parents[1]
)
TOOLS = runpy.run_path(str(ROOT / "scripts/audit_lock.py"))


def package():
    return {
        "known_compromised": False,
        "wheels": [],
        "osv": [{"id": "SYNTHETIC"}],
        "pypi_vulnerabilities": [],
    }


def test_lower_findings_only_pass_the_explicit_high_threshold():
    item = package()
    metadata = {"SYNTHETIC": {"severity": "LOW"}}
    assert TOOLS["package_blocks"](item, metadata, "any")
    assert not TOOLS["package_blocks"](item, metadata, "high")
    assert item["osv"] == [{"id": "SYNTHETIC"}]
    metadata["SYNTHETIC"]["severity"] = "HIGH"
    assert TOOLS["package_blocks"](item, metadata, "high")
    assert TOOLS["package_blocks"](item, {}, "high")


def test_compromise_or_unreviewed_hook_cannot_be_waived_by_severity():
    item = package()
    item["osv"] = []
    item["known_compromised"] = True
    assert TOOLS["package_blocks"](item, {}, "high")
    hooked = copy.deepcopy(item)
    hooked["known_compromised"] = False
    hooked["wheels"] = [{"install_hooks": [{"reviewed_dev_only": False}]}]
    assert TOOLS["package_blocks"](hooked, {}, "high")
