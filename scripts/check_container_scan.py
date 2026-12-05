"""Validate an unfiltered Grype report and gate actionable High/Critical findings.

Unfixed findings remain in the report and summary; they are not declared safe.
The default policy blocks every High/Critical finding. --policy fixable must be
chosen explicitly by the workflow. Scanner errors and unknown fix states fail.
"""

import argparse
import hashlib
import json
import os
import re
from datetime import UTC, datetime, timedelta
from pathlib import Path


def instant(value):
    result = datetime.fromisoformat(value)
    if result.tzinfo is None:
        raise ValueError("scan time must include a timezone")
    return result


def review(data, image_id, *, policy="all", now=None):
    now = now or datetime.now(UTC)
    descriptor = data["descriptor"]
    config = descriptor["configuration"]
    database = descriptor["db"]["status"]
    if descriptor["name"] != "grype" or descriptor["version"] != "0.121.3":
        raise ValueError("unexpected scanner")
    if not isinstance(data["matches"], list) or not data.get("distro"):
        raise ValueError("incomplete scan")
    if (
        data["source"]["type"] != "image"
        or data["source"]["target"]["imageID"] != image_id
    ):
        raise ValueError("scan does not match the built image")
    if (
        database["valid"] is not True
        or not now - timedelta(hours=48)
        <= instant(database["built"])
        <= now + timedelta(minutes=5)
        or not now - timedelta(hours=24)
        <= instant(descriptor["timestamp"])
        <= now + timedelta(minutes=5)
        or config["db"]["validate-age"] is not True
        or config["db"]["validate-by-hash-on-start"] is not True
    ):
        raise ValueError("stale or invalid scanner database/report")
    if (
        config["only-fixed"] is not False
        or config["only-notfixed"] is not False
        or config["ignore-wontfix"]
        or config["distro"]
        or config["exclude"]
        or config["vex-documents"]
        or config["vex-add"]
        or data.get("suppressedMatches")
    ):
        raise ValueError("filtered reports are forbidden")
    # These are Grype's default indirect kernel-header rules, not project waivers.
    defaults = {
        ("kernel-headers", "rpm"),
        ("linux(-.*)?-headers-.*", "deb"),
        ("linux-libc-dev", "deb"),
        ("linux-kbuild-.*", "deb"),
    }
    for rule in config["ignore"]:
        package = rule["package"]
        if (
            (package["name"], package["type"]) not in defaults
            or rule["match-type"] != "exact-indirect-match"
            or any(
                rule.get(k)
                for k in ("namespace", "vulnerability", "fix-state", "vex-status")
            )
        ):
            raise ValueError("custom scanner suppression is forbidden")
    for match in data.get("ignoredMatches", []):
        rules = match.get("appliedIgnoreRules", [])
        if not rules:
            raise ValueError("unapproved ignored finding")
        for rule in rules:
            package = rule["package"]
            if (
                (package["name"], package["type"]) not in defaults
                or rule["match-type"] != "exact-indirect-match"
                or any(
                    rule.get(k)
                    for k in ("namespace", "vulnerability", "fix-state", "vex-status")
                )
                or match["artifact"]["type"] != package["type"]
                or re.fullmatch(package["name"], match["artifact"]["name"]) is None
                or any(
                    detail["type"] != "exact-indirect-match"
                    for detail in match["matchDetails"]
                )
            ):
                raise ValueError("unapproved ignored finding")
    if policy not in {"all", "fixable"}:
        raise ValueError("unknown policy")
    blockers, unfixed = [], []
    for match in data["matches"]:
        vulnerability, artifact = match["vulnerability"], match["artifact"]
        if vulnerability["severity"] not in {"High", "Critical"}:
            continue
        fix = vulnerability["fix"]
        row = {
            "id": vulnerability["id"],
            "namespace": vulnerability["namespace"],
            "package": artifact["name"],
            "version": artifact["version"],
            "severity": vulnerability["severity"],
            "fix_state": fix["state"],
            "fixed_versions": fix["versions"],
        }
        if fix["state"] not in {"fixed", "not-fixed", "wont-fix", "unknown"}:
            raise ValueError("unrecognized fix state")
        if fix["state"] == "fixed" and not fix["versions"]:
            raise ValueError("fixed finding has no fixed version")
        if policy == "all" or fix["state"] in {"fixed", "unknown"} or fix["versions"]:
            blockers.append(row)
        else:
            unfixed.append(row)
    return {
        "policy": policy,
        "image_id": image_id,
        "raw_matches": len(data["matches"]),
        "blocking_matches": blockers,
        "unfixed_high_critical": unfixed,
        "status": "blocked" if blockers else "no_policy_blockers",
        "clean_image_claim": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--image-id", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--policy", choices=["all", "fixable"], default="all")
    args = parser.parse_args()
    try:
        raw = args.report.read_bytes()
        result = review(
            json.loads(raw), args.image_id.read_text().strip(), policy=args.policy
        )
        result["report_sha256"] = hashlib.sha256(raw).hexdigest()
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise SystemExit(f"Image scan rejected: {error}") from error
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    counts = {
        "policy": result["policy"],
        "blocking": len(result["blocking_matches"]),
        "unfixed_high_critical": len(result["unfixed_high_critical"]),
    }
    print(json.dumps(counts))
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with Path(summary).open("a") as stream:
            stream.write(
                f"### Image security review ({result['policy']} policy)\n\n"
                f"Blocking High/Critical matches: **{counts['blocking']}**. "
                f"High/Critical matches without an upstream fix: "
                f"**{counts['unfixed_high_critical']}**.\n\n"
                "Unfixed findings remain unresolved, not approved or declared safe. "
                "See the full raw scan and policy JSON in this run's artifacts.\n"
            )
    return 1 if result["blocking_matches"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
