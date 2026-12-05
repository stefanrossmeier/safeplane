"""Scan a saved image with bounded resources and disk-backed temporary storage."""

import argparse
import os
import subprocess
import tempfile
from pathlib import Path

IMAGES = {
    "syft": (
        "ghcr.io/anchore/syft:v1.57.1@sha256:"
        "03215d0e98b661d0ecbc8575dbc14d65be1743b5de5df6410aecb7e80f95b060"
    ),
    "grype": (
        "ghcr.io/anchore/grype:v0.121.3@sha256:"
        "13113eeceab017260370cf540e1d25442c59665fd07d1b09b66d63bb0c282887"
    ),
}


def scan(archive, reports, scanner, output):
    archive, reports = Path(archive).resolve(), Path(reports).resolve()
    if (
        not archive.is_file()
        or Path(output).name != output
        or output in {"", ".", ".."}
    ):
        raise ValueError("a saved image and output filename are required")
    reports.mkdir(parents=True, exist_ok=True)
    # Never use tmpfs for image extraction or advisory databases: on small hosts
    # it can exhaust RAM while OOM selection kills unrelated production services.
    with tempfile.TemporaryDirectory(
        prefix="image-scanner-", dir=os.environ.get("RUNNER_TEMP", "/var/tmp")
    ) as scratch:
        args = [
            "docker",
            "run",
            "--rm",
            "--read-only",
            "--memory",
            "2g",
            "--memory-swap",
            "2g",
            "--cpus",
            "1",
            "--pids-limit",
            "256",
            "--user",
            f"{os.getuid()}:{os.getgid()}",
            "--cap-drop",
            "ALL",
            "--security-opt",
            "no-new-privileges",
            "--mount",
            f"type=bind,src={scratch},dst=/tmp",
            "--mount",
            f"type=bind,src={archive},dst=/image.tar,readonly",
            "--mount",
            f"type=bind,src={reports},dst=/reports",
        ]
        if scanner == "grype":
            args += ["--env", "GRYPE_DB_CACHE_DIR=/tmp/grype-db"]
        args += [IMAGES[scanner], "docker-archive:/image.tar"]
        if scanner == "grype":
            args += ["-o", "json", "--file", f"/reports/{output}"]
        else:
            args += ["-o", f"cyclonedx-json=/reports/{output}"]
        subprocess.run(args, check=True, stdin=subprocess.DEVNULL, timeout=900)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--reports", type=Path, required=True)
    parser.add_argument("--scanner", choices=sorted(IMAGES), required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    scan(args.archive, args.reports, args.scanner, args.output)


if __name__ == "__main__":
    main()
