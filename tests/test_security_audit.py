"""Synthetic wheel integrity checks; no dependency code or network is used."""

import base64
import csv
import hashlib
import io
import runpy
import zipfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
TOOLS = runpy.run_path(str(ROOT / "scripts/audit_lock.py"))


def wheel(tmp_path, *, tamper=False, ambiguous=False):
    members = {
        "sample.py": b"safe fixture\n",
        "sample/vendor/tool-1.dist-info/RECORD": b"nested record\n",
    }
    rows = []
    for name, body in members.items():
        encoded = (
            base64.urlsafe_b64encode(hashlib.sha256(body).digest())
            .rstrip(b"=")
            .decode()
        )
        rows.append([name, "sha256=" + encoded, str(len(body))])
    rows.append(["sample-1.dist-info/RECORD", "", ""])
    record = io.StringIO()
    csv.writer(record).writerows(rows)
    members["sample-1.dist-info/RECORD"] = record.getvalue().encode()
    if tamper:
        members["sample.py"] = b"changed fixture\n"
    if ambiguous:
        members["other-1.dist-info/RECORD"] = b""
    path = tmp_path / "sample-1-py3-none-any.whl"
    with zipfile.ZipFile(path, "w") as archive:
        for name, body in members.items():
            archive.writestr(name, body)
    return {
        "url": "https://example.invalid/" + path.name,
        "hash": "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest(),
    }


def test_nested_vendor_record_does_not_hide_wheel_integrity(tmp_path):
    result = TOOLS["inspect_wheel"](wheel(tmp_path), tmp_path)
    assert result["record_verified"]


def test_corrupt_content_is_rejected_even_with_matching_archive_hash(tmp_path):
    with pytest.raises(ValueError, match="RECORD mismatch"):
        TOOLS["inspect_wheel"](wheel(tmp_path, tamper=True), tmp_path)


def test_multiple_top_level_records_are_rejected(tmp_path):
    with pytest.raises(ValueError, match="RECORD missing/ambiguous"):
        TOOLS["inspect_wheel"](wheel(tmp_path, ambiguous=True), tmp_path)
