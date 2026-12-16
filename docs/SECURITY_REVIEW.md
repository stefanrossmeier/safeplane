# Nightly security inspection

[Security inspection](../.github/workflows/security.yml) has one automatic run
every night at **03:53 Europe/Berlin**, with timezone-aware scheduling.
Manual dispatch is available for operator retries. Pushes and pull requests do
not start extra full inspections; regular CI continues on its configured events.
GitHub may delay scheduled starts. No deployment secrets, model calls or Telegram
sends are needed.

Configure GitHub Actions email notifications to **Only notify for failed workflows**
to receive failure emails.

## Policy

The image gate blocks **fixable High/Critical** findings. It also blocks High/Critical
findings with an unknown fix state, an inconsistent fixed-version list, invalid
scan identity, stale/invalid advisory databases, filtered reports or scanner errors.
A new upstream fix therefore turns a previously unfixed finding into a blocker.

High/Critical findings marked `not-fixed` or `wont-fix` with no fixed version remain
**unresolved**. They are counted in the Actions summary and retained in full in
`image-advisories.json` and `image-policy.json`. Passing this policy does not declare
them harmless, approve deployment/release, or assert a clean image. Lower severities
also remain in the raw report. This policy was selected by the repository operator
on 2026-12-05; it replaces the previous all-findings threshold and unused broad
"restricted profile" disposition records. The prior records remain in Git history.

## Collection and enforcement

Builds record the source revision, image ID and archive hash. Pinned Syft produces
a full SBOM. Pinned Grype scans an image archive with fresh advisory data and no
project ignore rules, VEX or severity/fix filtering. Scanner containers run without
the Docker socket, with a read-only root, dropped capabilities, temporary cache
and the runner UID. Grype's default indirect kernel-header exclusions are retained
and validated; they are not project-specific advisory waivers.

The raw scanner must succeed. A separate `scripts/check_container_scan.py` step
validates its identity, freshness and image ID, enforces policy and writes the
summary. Independent jobs continue collecting evidence when another job fails.
Reports are Actions artifacts retained for 30 days; scanner/build/network errors
never count as a successful review. Keep private runtime evidence and credentials
out of public build inputs and artifacts.

## Safeplane inputs

The matrix builds all ten production Python service Dockerfiles, including
`dev-workspace`. Development requirements are resolved into a temporary uv lock
before OSV/PyPI and static wheel integrity/hook inspection. This records a fresh
candidate resolution; Safeplane has no committed runtime lock or immutable release
manifest and does not claim reproducible previously deployed bits.

APT security updates remain enabled. After installing each service, its image
removes pip, setuptools, wheel and ensurepip: these installers and their vulnerable
vendored libraries are not used by the running services. Installed service code
remains present. Runtime behavior is verified by service tests and health checks.

## Scanner resource isolation

Scanner extraction and advisory databases use a private, disk-backed temporary
directory under `RUNNER_TEMP` (or `/var/tmp`), removed after each invocation.
Each scanner is limited to 2 GiB memory, no additional swap, one CPU and 256 PIDs.
The root remains read-only and the Docker socket is never mounted. Resource-limit
or scanner failures fail the job; they never become a clean result.

Do not run full-image security scans on a production host. Use the isolated CI
runners and deploy their validated inputs. In particular, never put large image
extraction/database scratch in unrestricted tmpfs: it consumes host RAM and can
trigger global OOM kills. Container limits are required even for one-off scans.

The Python advisory job explicitly uses the same High/Critical threshold.
It resolves OSV/PyPI IDs against current primary OSV severity metadata. Missing or
unknown severity and collection errors fail closed. Lower findings stay in the
report and summary; compromised packages, wheel integrity failures and unreviewed
install hooks always block. The standalone audit defaults to the stricter `any`
threshold unless explicitly changed.
