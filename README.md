# SSDLC Security Integration in GitLab CI/CD

Automated security pipeline: SAST, SCA, secret detection, container scanning,
quality gates, MR checks, reusable templates, and HTML reporting.

## Live pipeline (GitLab)

- Templates: https://gitlab.com/minakerimli/ci-templates
- Demo app:  https://gitlab.com/minakerimli/demo-app

## Architecture

ci-templates (v1.0.0) --include--> demo-app pipeline
build -> test (SAST, SCA, secrets, container) -> security-gate -> report -> pages

## What it covers

| Requirement | Implementation |
|---|---|
| SAST | ci-templates/templates/sast.yml |
| SCA | ci-templates/templates/sca.yml |
| Secret detection | ci-templates/templates/secrets.yml |
| Container scanning | ci-templates/templates/container.yml |
| Quality gates | ci-templates/templates/gate.yml (threshold, exceptions, fail-closed) |
| MR checks | pipeline runs on MRs; merge blocked on failure |
| Reusable templates | spec:inputs, version-tagged v1.0.0 |
| Reporting | HTML report on GitLab Pages, JSON artifacts |

## Evidence

See `evidence/` for pipeline screenshots:
- `01-pipeline-failed-missing-scanner.png` — pipeline blocked when a scanner report is missing
- `02-gate-log-failing-closed.png` — gate log showing fail-closed behavior
- `03-gate-summary-artifact.png` — gate-summary.txt artifact

## Notes

- The demo app contains fake credentials for testing secret detection. They are deliberate and not real.
- The GitLab projects are the live execution environment; this GitHub repo is the portfolio mirror.