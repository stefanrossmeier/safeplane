# Image advisory rationale — 2026-12-03

## acl

### calendar-task

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the calendar-task MCP server: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `acl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-54369 | High | wont-fix | libacl1@2.3.2-2+b1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-54370 | High | wont-fix | libacl1@2.3.2-2+b1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### cli

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the CLI connector: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `acl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-54369 | High | wont-fix | libacl1@2.3.2-2+b1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-54370 | High | wont-fix | libacl1@2.3.2-2+b1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### harness

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the Safeplane harness: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `acl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-54369 | High | wont-fix | libacl1@2.3.2-2+b1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-54370 | High | wont-fix | libacl1@2.3.2-2+b1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### model-gateway

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the model gateway: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `acl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-54369 | High | wont-fix | libacl1@2.3.2-2+b1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-54370 | High | wont-fix | libacl1@2.3.2-2+b1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### notification-task

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the notification-task MCP server: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `acl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-54369 | High | wont-fix | libacl1@2.3.2-2+b1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-54370 | High | wont-fix | libacl1@2.3.2-2+b1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### scheduler

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the scheduler: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `acl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-54369 | High | wont-fix | libacl1@2.3.2-2+b1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-54370 | High | wont-fix | libacl1@2.3.2-2+b1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### telegram

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the Telegram connector: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `acl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-54369 | High | wont-fix | libacl1@2.3.2-2+b1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-54370 | High | wont-fix | libacl1@2.3.2-2+b1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### web-research-agent

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the web research agent: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `acl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-54369 | High | wont-fix | libacl1@2.3.2-2+b1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-54370 | High | wont-fix | libacl1@2.3.2-2+b1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### web-research-gateway

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the web research gateway: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `acl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-54369 | High | wont-fix | libacl1@2.3.2-2+b1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-54370 | High | wont-fix | libacl1@2.3.2-2+b1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

## compiler-runtime

### calendar-task

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the calendar-task MCP server: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `compiler-runtime` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-102010 | High | wont-fix | gcc-14-base@14.2.0-19 (deb); libgcc-s1@14.2.0-19 (deb); libstdc++6@14.2.0-19 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95619 | High | wont-fix | gcc-14-base@14.2.0-19 (deb); libgcc-s1@14.2.0-19 (deb); libstdc++6@14.2.0-19 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### cli

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the CLI connector: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `compiler-runtime` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-102010 | High | wont-fix | gcc-14-base@14.2.0-19 (deb); libgcc-s1@14.2.0-19 (deb); libstdc++6@14.2.0-19 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95619 | High | wont-fix | gcc-14-base@14.2.0-19 (deb); libgcc-s1@14.2.0-19 (deb); libstdc++6@14.2.0-19 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### harness

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the Safeplane harness: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `compiler-runtime` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-102010 | High | wont-fix | gcc-14-base@14.2.0-19 (deb); libgcc-s1@14.2.0-19 (deb); libstdc++6@14.2.0-19 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95619 | High | wont-fix | gcc-14-base@14.2.0-19 (deb); libgcc-s1@14.2.0-19 (deb); libstdc++6@14.2.0-19 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### model-gateway

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the model gateway: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `compiler-runtime` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-102010 | High | wont-fix | gcc-14-base@14.2.0-19 (deb); libgcc-s1@14.2.0-19 (deb); libstdc++6@14.2.0-19 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95619 | High | wont-fix | gcc-14-base@14.2.0-19 (deb); libgcc-s1@14.2.0-19 (deb); libstdc++6@14.2.0-19 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### notification-task

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the notification-task MCP server: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `compiler-runtime` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-102010 | High | wont-fix | gcc-14-base@14.2.0-19 (deb); libgcc-s1@14.2.0-19 (deb); libstdc++6@14.2.0-19 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95619 | High | wont-fix | gcc-14-base@14.2.0-19 (deb); libgcc-s1@14.2.0-19 (deb); libstdc++6@14.2.0-19 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### scheduler

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the scheduler: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `compiler-runtime` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-102010 | High | wont-fix | gcc-14-base@14.2.0-19 (deb); libgcc-s1@14.2.0-19 (deb); libstdc++6@14.2.0-19 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95619 | High | wont-fix | gcc-14-base@14.2.0-19 (deb); libgcc-s1@14.2.0-19 (deb); libstdc++6@14.2.0-19 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### telegram

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the Telegram connector: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `compiler-runtime` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-102010 | High | wont-fix | gcc-14-base@14.2.0-19 (deb); libgcc-s1@14.2.0-19 (deb); libstdc++6@14.2.0-19 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95619 | High | wont-fix | gcc-14-base@14.2.0-19 (deb); libgcc-s1@14.2.0-19 (deb); libstdc++6@14.2.0-19 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### web-research-agent

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the web research agent: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `compiler-runtime` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-102010 | High | wont-fix | gcc-14-base@14.2.0-19 (deb); libgcc-s1@14.2.0-19 (deb); libstdc++6@14.2.0-19 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95619 | High | wont-fix | gcc-14-base@14.2.0-19 (deb); libgcc-s1@14.2.0-19 (deb); libstdc++6@14.2.0-19 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### web-research-gateway

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the web research gateway: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `compiler-runtime` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-102010 | High | wont-fix | gcc-14-base@14.2.0-19 (deb); libgcc-s1@14.2.0-19 (deb); libstdc++6@14.2.0-19 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95619 | High | wont-fix | gcc-14-base@14.2.0-19 (deb); libgcc-s1@14.2.0-19 (deb); libstdc++6@14.2.0-19 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

## curl

### harness

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the Safeplane harness: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `curl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-10536 | Critical | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-107928 | High | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-107929 | High | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-11856 | Critical | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-12064 | High | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-13608 | High | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-18924 | Critical | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-19931 | Critical | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-80229 | High | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-80230 | High | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-80255 | High | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-82209 | High | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-86409 | High | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-86410 | High | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-86414 | Critical | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-87862 | High | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-87863 | High | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-87864 | High | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-87865 | High | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-8926 | Critical | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-8932 | High | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-9079 | Critical | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-9080 | High | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-92386 | High | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-92387 | High | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-92388 | Critical | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-92389 | High | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-92390 | High | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-92391 | High | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-94266 | High | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-9545 | High | wont-fix | libcurl3t64-gnutls@8.14.1-2+deb13u7 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

## expat

### harness

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the Safeplane harness: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `expat` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-113351 | High | wont-fix | libexpat1@2.9.0-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-115506 | High | wont-fix | libexpat1@2.9.0-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-117610 | High | not-fixed | libexpat1@2.9.0-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-118370 | High | not-fixed | libexpat1@2.9.0-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-137992 | High | not-fixed | libexpat1@2.9.0-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-141595 | High | not-fixed | libexpat1@2.9.0-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-141596 | High | not-fixed | libexpat1@2.9.0-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

## git

### harness

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the Safeplane harness: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `git` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-105437 | High | not-fixed | git-man@1:2.47.3-0+deb13u1 (deb); git@1:2.47.3-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-111760 | High | not-fixed | git-man@1:2.47.3-0+deb13u1 (deb); git@1:2.47.3-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

## glibc

### calendar-task

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the calendar-task MCP server: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `glibc` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-84243 | High | wont-fix | libc-bin@2.41-12+deb13u5 (deb); libc6@2.41-12+deb13u5 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### cli

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the CLI connector: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `glibc` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-84243 | High | wont-fix | libc-bin@2.41-12+deb13u5 (deb); libc6@2.41-12+deb13u5 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### harness

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the Safeplane harness: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `glibc` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-84243 | High | wont-fix | libc-bin@2.41-12+deb13u5 (deb); libc6@2.41-12+deb13u5 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### model-gateway

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the model gateway: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `glibc` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-84243 | High | wont-fix | libc-bin@2.41-12+deb13u5 (deb); libc6@2.41-12+deb13u5 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### notification-task

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the notification-task MCP server: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `glibc` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-84243 | High | wont-fix | libc-bin@2.41-12+deb13u5 (deb); libc6@2.41-12+deb13u5 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### scheduler

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the scheduler: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `glibc` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-84243 | High | wont-fix | libc-bin@2.41-12+deb13u5 (deb); libc6@2.41-12+deb13u5 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### telegram

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the Telegram connector: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `glibc` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-84243 | High | wont-fix | libc-bin@2.41-12+deb13u5 (deb); libc6@2.41-12+deb13u5 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### web-research-agent

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the web research agent: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `glibc` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-84243 | High | wont-fix | libc-bin@2.41-12+deb13u5 (deb); libc6@2.41-12+deb13u5 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### web-research-gateway

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the web research gateway: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `glibc` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-84243 | High | wont-fix | libc-bin@2.41-12+deb13u5 (deb); libc6@2.41-12+deb13u5 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

## kerberos

### harness

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the Safeplane harness: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `kerberos` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-107778 | High | wont-fix | libgssapi-krb5-2@1.21.3-5+deb13u2 (deb); libk5crypto3@1.21.3-5+deb13u2 (deb); libkrb5-3@1.21.3-5+deb13u2 (deb); libkrb5support0@1.21.3-5+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

## ncurses

### calendar-task

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the calendar-task MCP server: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `ncurses` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2025-69720 | High | wont-fix | libncursesw6@6.5+20250216-2 (deb); libtinfo6@6.5+20250216-2 (deb); ncurses-base@6.5+20250216-2 (deb); ncurses-bin@6.5+20250216-2 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### cli

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the CLI connector: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `ncurses` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2025-69720 | High | wont-fix | libncursesw6@6.5+20250216-2 (deb); libtinfo6@6.5+20250216-2 (deb); ncurses-base@6.5+20250216-2 (deb); ncurses-bin@6.5+20250216-2 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### harness

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the Safeplane harness: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `ncurses` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2025-69720 | High | wont-fix | libncursesw6@6.5+20250216-2 (deb); libtinfo6@6.5+20250216-2 (deb); ncurses-base@6.5+20250216-2 (deb); ncurses-bin@6.5+20250216-2 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### model-gateway

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the model gateway: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `ncurses` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2025-69720 | High | wont-fix | libncursesw6@6.5+20250216-2 (deb); libtinfo6@6.5+20250216-2 (deb); ncurses-base@6.5+20250216-2 (deb); ncurses-bin@6.5+20250216-2 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### notification-task

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the notification-task MCP server: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `ncurses` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2025-69720 | High | wont-fix | libncursesw6@6.5+20250216-2 (deb); libtinfo6@6.5+20250216-2 (deb); ncurses-base@6.5+20250216-2 (deb); ncurses-bin@6.5+20250216-2 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### scheduler

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the scheduler: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `ncurses` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2025-69720 | High | wont-fix | libncursesw6@6.5+20250216-2 (deb); libtinfo6@6.5+20250216-2 (deb); ncurses-base@6.5+20250216-2 (deb); ncurses-bin@6.5+20250216-2 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### telegram

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the Telegram connector: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `ncurses` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2025-69720 | High | wont-fix | libncursesw6@6.5+20250216-2 (deb); libtinfo6@6.5+20250216-2 (deb); ncurses-base@6.5+20250216-2 (deb); ncurses-bin@6.5+20250216-2 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### web-research-agent

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the web research agent: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `ncurses` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2025-69720 | High | wont-fix | libncursesw6@6.5+20250216-2 (deb); libtinfo6@6.5+20250216-2 (deb); ncurses-base@6.5+20250216-2 (deb); ncurses-bin@6.5+20250216-2 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### web-research-gateway

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the web research gateway: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `ncurses` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2025-69720 | High | wont-fix | libncursesw6@6.5+20250216-2 (deb); libtinfo6@6.5+20250216-2 (deb); ncurses-base@6.5+20250216-2 (deb); ncurses-bin@6.5+20250216-2 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

## openssl

### calendar-task

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the calendar-task MCP server: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `openssl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-107493 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-107494 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-107496 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-121482 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-124709 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-84786 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-88823 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95691 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95692 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### cli

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the CLI connector: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `openssl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-107493 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-107494 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-107496 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-121482 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-124709 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-84786 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-88823 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95691 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95692 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### harness

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the Safeplane harness: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `openssl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-107493 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-107494 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-107496 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-121482 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-124709 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-84786 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-88823 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95691 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95692 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### model-gateway

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the model gateway: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `openssl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-107493 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-107494 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-107496 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-121482 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-124709 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-84786 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-88823 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95691 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95692 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### notification-task

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the notification-task MCP server: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `openssl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-107493 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-107494 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-107496 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-121482 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-124709 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-84786 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-88823 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95691 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95692 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### scheduler

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the scheduler: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `openssl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-107493 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-107494 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-107496 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-121482 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-124709 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-84786 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-88823 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95691 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95692 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### telegram

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the Telegram connector: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `openssl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-107493 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-107494 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-107496 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-121482 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-124709 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-84786 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-88823 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95691 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95692 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### web-research-agent

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the web research agent: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `openssl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-107493 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-107494 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-107496 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-121482 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-124709 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-84786 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-88823 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95691 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95692 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### web-research-gateway

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the web research gateway: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `openssl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-107493 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-107494 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-107496 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-121482 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-124709 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-84786 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-88823 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95691 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-95692 | High | wont-fix | libssl3t64@3.5.9-1~deb13u1 (deb); openssl-provider-legacy@3.5.9-1~deb13u1 (deb); openssl@3.5.9-1~deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

## perl

### calendar-task

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the calendar-task MCP server: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `perl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-82560 | High | wont-fix | perl-base@5.40.1-6+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-9538 | High | wont-fix | perl-base@5.40.1-6+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### cli

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the CLI connector: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `perl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-82560 | High | wont-fix | perl-base@5.40.1-6+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-9538 | High | wont-fix | perl-base@5.40.1-6+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### harness

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the Safeplane harness: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `perl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-82560 | High | wont-fix | libperl5.40@5.40.1-6+deb13u1 (deb); perl-base@5.40.1-6+deb13u1 (deb); perl-modules-5.40@5.40.1-6+deb13u1 (deb); perl@5.40.1-6+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-9538 | High | wont-fix | libperl5.40@5.40.1-6+deb13u1 (deb); perl-base@5.40.1-6+deb13u1 (deb); perl-modules-5.40@5.40.1-6+deb13u1 (deb); perl@5.40.1-6+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### model-gateway

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the model gateway: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `perl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-82560 | High | wont-fix | perl-base@5.40.1-6+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-9538 | High | wont-fix | perl-base@5.40.1-6+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### notification-task

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the notification-task MCP server: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `perl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-82560 | High | wont-fix | perl-base@5.40.1-6+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-9538 | High | wont-fix | perl-base@5.40.1-6+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### scheduler

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the scheduler: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `perl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-82560 | High | wont-fix | perl-base@5.40.1-6+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-9538 | High | wont-fix | perl-base@5.40.1-6+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### telegram

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the Telegram connector: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `perl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-82560 | High | wont-fix | perl-base@5.40.1-6+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-9538 | High | wont-fix | perl-base@5.40.1-6+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### web-research-agent

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the web research agent: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `perl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-82560 | High | wont-fix | perl-base@5.40.1-6+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-9538 | High | wont-fix | perl-base@5.40.1-6+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### web-research-gateway

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the web research gateway: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `perl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-82560 | High | wont-fix | perl-base@5.40.1-6+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-9538 | High | wont-fix | perl-base@5.40.1-6+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

## python-packaging

### cli

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the CLI connector: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The fixed-state findings are for the Python packaging helpers `jaraco-context` and `wheel`. Their affected helper operations are used for building or installing distributions, not by this service's production Python process. The restricted-profile exception is limited to the exact fixed-state component/CVE tuples below; if runtime package-building or installation is introduced, this assessment must be revisited.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| GHSA-58pv-8j8x-9vj2 | High | fixed | jaraco-context@5.3.0 (python) | not_affected_restricted_profile |
| GHSA-8rrh-rw8j-w5fx | High | fixed | wheel@0.45.1 (python) | not_affected_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### harness

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the Safeplane harness: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The fixed-state findings are for the Python packaging helpers `jaraco-context` and `wheel`. Their affected helper operations are used for building or installing distributions, not by this service's production Python process. The restricted-profile exception is limited to the exact fixed-state component/CVE tuples below; if runtime package-building or installation is introduced, this assessment must be revisited.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| GHSA-58pv-8j8x-9vj2 | High | fixed | jaraco-context@5.3.0 (python) | not_affected_restricted_profile |
| GHSA-8rrh-rw8j-w5fx | High | fixed | wheel@0.45.1 (python) | not_affected_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### model-gateway

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the model gateway: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The fixed-state findings are for the Python packaging helpers `jaraco-context` and `wheel`. Their affected helper operations are used for building or installing distributions, not by this service's production Python process. The restricted-profile exception is limited to the exact fixed-state component/CVE tuples below; if runtime package-building or installation is introduced, this assessment must be revisited.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| GHSA-58pv-8j8x-9vj2 | High | fixed | jaraco-context@5.3.0 (python) | not_affected_restricted_profile |
| GHSA-8rrh-rw8j-w5fx | High | fixed | wheel@0.45.1 (python) | not_affected_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### notification-task

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the notification-task MCP server: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The fixed-state findings are for the Python packaging helpers `jaraco-context` and `wheel`. Their affected helper operations are used for building or installing distributions, not by this service's production Python process. The restricted-profile exception is limited to the exact fixed-state component/CVE tuples below; if runtime package-building or installation is introduced, this assessment must be revisited.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| GHSA-58pv-8j8x-9vj2 | High | fixed | jaraco-context@5.3.0 (python) | not_affected_restricted_profile |
| GHSA-8rrh-rw8j-w5fx | High | fixed | wheel@0.45.1 (python) | not_affected_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### scheduler

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the scheduler: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The fixed-state findings are for the Python packaging helpers `jaraco-context` and `wheel`. Their affected helper operations are used for building or installing distributions, not by this service's production Python process. The restricted-profile exception is limited to the exact fixed-state component/CVE tuples below; if runtime package-building or installation is introduced, this assessment must be revisited.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| GHSA-58pv-8j8x-9vj2 | High | fixed | jaraco-context@5.3.0 (python) | not_affected_restricted_profile |
| GHSA-8rrh-rw8j-w5fx | High | fixed | wheel@0.45.1 (python) | not_affected_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### telegram

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the Telegram connector: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The fixed-state findings are for the Python packaging helpers `jaraco-context` and `wheel`. Their affected helper operations are used for building or installing distributions, not by this service's production Python process. The restricted-profile exception is limited to the exact fixed-state component/CVE tuples below; if runtime package-building or installation is introduced, this assessment must be revisited.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| GHSA-58pv-8j8x-9vj2 | High | fixed | jaraco-context@5.3.0 (python) | not_affected_restricted_profile |
| GHSA-8rrh-rw8j-w5fx | High | fixed | wheel@0.45.1 (python) | not_affected_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

## sasl

### harness

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the Safeplane harness: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `sasl` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-107161 | High | wont-fix | libsasl2-2@2.1.28+dfsg1-9 (deb); libsasl2-modules-db@2.1.28+dfsg1-9 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

## sqlite

### calendar-task

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the calendar-task MCP server: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `sqlite` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-119373 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-119374 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-119379 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### cli

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the CLI connector: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `sqlite` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-119373 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-119374 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-119379 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### harness

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the Safeplane harness: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `sqlite` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-119373 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-119374 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-119379 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### model-gateway

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the model gateway: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `sqlite` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-119373 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-119374 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-119379 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### notification-task

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the notification-task MCP server: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `sqlite` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-119373 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-119374 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-119379 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### scheduler

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the scheduler: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `sqlite` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-119373 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-119374 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-119379 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### telegram

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the Telegram connector: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `sqlite` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-119373 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-119374 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-119379 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### web-research-agent

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the web research agent: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `sqlite` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-119373 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-119374 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-119379 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### web-research-gateway

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the web research gateway: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `sqlite` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-119373 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-119374 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-119379 | High | wont-fix | libsqlite3-0@3.46.1-7+deb13u2 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

## util-linux

### calendar-task

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the calendar-task MCP server: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `util-linux` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-76642 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78408 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78409 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78410 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### cli

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the CLI connector: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `util-linux` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-76642 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78408 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78409 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78410 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### harness

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the Safeplane harness: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `util-linux` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-76642 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78408 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78409 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78410 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### model-gateway

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the model gateway: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `util-linux` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-76642 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78408 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78409 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78410 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### notification-task

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the notification-task MCP server: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `util-linux` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-76642 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78408 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78409 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78410 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### scheduler

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the scheduler: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `util-linux` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-76642 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78408 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78409 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78410 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### telegram

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the Telegram connector: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `util-linux` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-76642 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78408 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78409 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78410 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### web-research-agent

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the web research agent: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `util-linux` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-76642 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78408 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78409 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78410 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.

### web-research-gateway

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

#### Candidate and applicability

This is the web research gateway: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The listed `util-linux` packages are Debian 13.8 base-image packages. Grype reports `wont-fix` or `not-fixed`, with no fixed version available in this scan. The repository owner accepts these specific residual findings through the assessment expiry. This is not a claim that the package is unreachable: core libraries such as `libc` and `util-linux` may be linked or used by the process.

#### Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| CVE-2026-76642 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78408 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78409 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |
| CVE-2026-78410 | High | wont-fix | bsdutils@1:2.41.5-0+deb13u1 (deb); libblkid1@2.41.5-0+deb13u1 (deb); liblastlog2-2@2.41.5-0+deb13u1 (deb); libmount1@2.41.5-0+deb13u1 (deb); libsmartcols1@2.41.5-0+deb13u1 (deb); libuuid1@2.41.5-0+deb13u1 (deb); login@1:4.16.0-2+really2.41.5-0+deb13u1 (deb); mount@2.41.5-0+deb13u1 (deb); util-linux@2.41.5-0+deb13u1 (deb) | no_upstream_fix_accepted_restricted_profile |

#### Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.
