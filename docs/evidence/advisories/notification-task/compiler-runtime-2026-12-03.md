# notification-task / compiler-runtime image-advisory assessment — 2026-12-03

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

## Candidate and applicability

This is the notification-task MCP server: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `compiler-runtime` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

## Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-102010 | High | wont-fix | gcc-14-base@14.2.0-19 (deb); libgcc-s1@14.2.0-19 (deb); libstdc++6@14.2.0-19 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95619 | High | wont-fix | gcc-14-base@14.2.0-19 (deb); libgcc-s1@14.2.0-19 (deb); libstdc++6@14.2.0-19 (deb) | no_upstream_fix_accepted_restricted_profile |

## Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.
