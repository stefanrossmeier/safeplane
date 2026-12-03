# Daily security review

[Dependency and container security review](../.github/workflows/security.yml) runs
on changes to security-relevant inputs, pull requests, manual dispatch, and every
day at 06:51 UTC (07:51 CET / 08:51 CEST). GitHub schedules can be delayed.
It requires no provider, deployment or application secrets and makes no LLM calls.

The workflow adapts llm-gateway's static dependency and container review to this
repository. Actions and Syft/Grype scanner images are pinned to immutable identities.
Scanner containers receive a read-only saved image archive, not the Docker socket.
They drop capabilities, run as the runner UID, use a read-only root and temporary
cache, and fetch fresh advisory data on each run. Builds use isolated GitHub runners.
Reports identify the inspected commit, image ID, archive hash, SBOM, scanner version
and advisory database. Independent jobs continue collecting evidence if another fails.

The container job builds the candidate, produces a CycloneDX SBOM and records raw
Grype JSON for nine Python service images. The checked-in workflow currently
fails the raw scan on `--fail-on high`; wiring the checker as an enforcement step
requires a separate workflow update. The checker fails closed unless every High/Critical
component/advisory tuple is covered by a current, owner-approved assessment bound
to the exact Grype image identity, scanner policy and recorded scan. The assessment
expires after 30 days. A changed image identity, missing scan, stale scanner
database, changed finding set, altered rationale or expired approval fails the job.
There is no blanket suppression or automatic fix, and the dispositions are not a
general clean-scan or release claim. Lower severities remain visible in the
artifact. Network, scanner, checker or build errors fail; they never count as a
clean security review.

The nine recorded scans share one assessment and one candidate profile, each
keyed by image, and one hash-pinned family rationale document under
`docs/evidence/advisories/`. Invoke the checker with `--image` and the
consolidated assessment and profile; missing or unknown image entries fail closed.

The reviewed matrix covers the harness, model gateway, web research agent and
gateway, Telegram and CLI connectors, scheduler, and calendar-task and
notification-task MCP services, using their Compose build contexts. `dev-workspace`
is outside this nine-image disposition set. Test fixtures are excluded. Safeplane
has no dependency lock or immutable release manifest, so
these scans describe freshly resolved candidate images, not exact previously
deployed/released bits. The image SBOM covers installed runtime dependencies. A separate job resolves
`requirements-dev.txt` into a temporary review-only uv lock without installing
target code, then runs the gateway's OSV/PyPI and static wheel integrity/hook audit.
It retains the generated lock as evidence of that day's resolution, not an
existing deployed environment. Advisories or unreviewed hooks fail the job. The
copied audit retains its [MIT notice](security-review-third-party-MIT.txt). Runtime
wheel-install-hook analysis is outside the image scanner's scope. Commit locks
before claiming reproducible dependency review.

Download reports from the Actions run's artifacts (30-day retention). Public
repository Actions logs/artifacts are public; keep private operational evidence
and credentials out of build inputs and reports. These are separate from the
Samson nightly agent reviews and their private review-results repository.

Unlike llm-gateway, this repository has no matching trusted immutable release
manifest/disposition system. The workflow does not copy gateway release IDs,
asset hashes, private profiles or claim release approval.
