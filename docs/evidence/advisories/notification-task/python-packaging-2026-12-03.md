# notification-task / python-packaging image-advisory assessment — 2026-12-03

Reviewed 2026-12-03; assessment expires 2027-01-02T00:00:00+00:00.

## Candidate and applicability

This is the notification-task MCP server: a plain Python service built on a digest-pinned `python:3.11-slim` or `python:3.12-slim` base with an APT upgrade layer. The production process does not compile C code or run an interactive shell.

The fixed-state findings are for the Python packaging helpers `jaraco-context` and `wheel`. Their affected helper operations are used for building or installing distributions, not by this service's production Python process. The restricted-profile exception is limited to the exact fixed-state component/CVE tuples below; if runtime package-building or installation is introduced, this assessment must be revisited.

## Reviewed findings

| Advisory | Severity | Grype fix state | Components | Disposition |
| --- | --- | --- | --- | --- |
| GHSA-58pv-8j8x-9vj2 | High | fixed | jaraco-context@5.3.0 (python) | not_affected_restricted_profile |
| GHSA-8rrh-rw8j-w5fx | High | fixed | wheel@0.45.1 (python) | not_affected_restricted_profile |

## Approval

Repository owner approval: 2026-12-03. This assessment applies only to the exact Grype image identity and restricted production profile recorded in its paired evidence; it is not a general clean-scan or release claim.
