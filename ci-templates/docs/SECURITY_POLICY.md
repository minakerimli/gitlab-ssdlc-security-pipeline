# SSDLC Security Policy

## Scanners
| Control | Tool | Stage | Report |
|---|---|---|---|
| SAST | GitLab SAST (Semgrep) | test | gl-sast-report.json |
| SCA | GitLab Dependency Scanning | test | gl-dependency-scanning-report.json |
| Secret detection | GitLab Secret Detection | test | gl-secret-detection-report.json |
| Container scanning | GitLab Container Scanning (Trivy) | test | gl-container-scanning-report.json |

## Severity policy
| Severity | Action |
|---|---|
| Critical | Block merge |
| High | Block merge (default threshold, configurable via `severity_threshold`) |
| Medium | Warn, fix within 30 days |
| Low / Info | Track only |

## Exceptions (accepted risk)
1. Open an issue describing the finding, risk, and mitigation.
2. Get Security team approval on the issue.
3. Add the CVE/rule ID to `.security-exceptions` with a comment containing the issue link and expiry date.
4. Review exceptions quarterly; remove expired entries.

## Secrets
Any detected secret must be **revoked/rotated immediately**; deleting it from the code is not enough because it remains in git history.

## SLAs
Critical: 7 days. High: 14 days. Medium: 30 days.
