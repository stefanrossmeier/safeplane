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

The container job builds the repository's current candidate, produces a CycloneDX
SBOM and scans installed language/OS packages. High/critical advisories fail; lower
severities remain in the artifact. There is no blanket suppression or automatic
fix. Inspect a failure's logs and JSON, validate applicability, then update inputs
or add a narrowly justified, expiring disposition in a separate reviewed change.
Network, scanner or build errors also fail; they never count as a clean security review.

The matrix covers ten application images, including optional Telegram, research
and developer services, using the same build contexts as Compose. Test fixtures
are excluded. Safeplane has no dependency lock or immutable release manifest, so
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
