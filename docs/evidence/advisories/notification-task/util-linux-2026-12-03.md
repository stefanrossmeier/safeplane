# notification-task / util-linux image-advisory assessment — 2026-12-03

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

## Candidate and applicability

This is the notification-task MCP server: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `util-linux` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

## Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-76642 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78408 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78409 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78410 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

## Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.
