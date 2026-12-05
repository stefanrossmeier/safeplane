"""Scanner extraction must not compete with production for unbounded RAM."""

import runpy
import subprocess
from pathlib import Path

import pytest

ROOT = (
    Path(__file__).resolve().parents[2]
    if Path(__file__).parent.name == "offline"
    else Path(__file__).resolve().parents[1]
)
TOOLS = runpy.run_path(str(ROOT / "scripts/run_image_scanner.py"))


@pytest.mark.parametrize("scanner", ["syft", "grype"])
def test_disk_scratch_hard_limits_and_scanner_errors(tmp_path, monkeypatch, scanner):
    archive = tmp_path / "image.tar"
    archive.write_bytes(b"synthetic archive: target code must never execute")
    monkeypatch.setenv("RUNNER_TEMP", str(tmp_path))
    called = []

    def run(args, **kwargs):
        called.append(args)
        assert args[args.index("--memory") + 1] == "2g"
        assert args[args.index("--memory-swap") + 1] == "2g"
        assert args[args.index("--cpus") + 1] == "1"
        assert "--tmpfs" not in args
        mounts = [args[i + 1] for i, value in enumerate(args) if value == "--mount"]
        scratch = next(value for value in mounts if value.endswith(",dst=/tmp"))
        directory = Path(scratch.split("src=", 1)[1].split(",", 1)[0])
        assert directory.is_dir()
        assert directory.parent == tmp_path
        assert not any("docker.sock" in value for value in args)
        assert kwargs["check"] is True
        assert kwargs["timeout"] == 900
        raise subprocess.CalledProcessError(137, args)

    monkeypatch.setattr(subprocess, "run", run)
    with pytest.raises(subprocess.CalledProcessError):
        TOOLS["scan"](archive, tmp_path / "reports", scanner, "scan.json")
    assert called
    assert not list(tmp_path.glob("image-scanner-*"))
