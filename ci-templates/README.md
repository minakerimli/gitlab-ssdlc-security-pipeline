# ci-templates - Centralized SSDLC security templates

Reusable GitLab CI/CD templates implementing SAST, SCA, secret detection, container scanning,
a quality gate and vulnerability reporting.

## Modules
| File | Purpose | Inputs |
|---|---|---|
| `templates/sast.yml` | SAST | `excluded_paths` |
| `templates/sca.yml` | Dependency scanning | - |
| `templates/secrets.yml` | Secret detection | `historic_scan` |
| `templates/container.yml` | Build image + container scan | `dockerfile`, `context` |
| `templates/gate.yml` | Quality gate (blocks pipeline) | `severity_threshold`, `exceptions_file`, `require_all_scanners` |
| `templates/report.yml` | HTML/MD report + GitLab Pages | `publish_pages` |

## Usage
See `demo-app/.gitlab-ci.yml`. Pin to a **tag** (`ref: v1.0.0`), never `main`.

## Release
```
git tag v1.0.0 && git push origin v1.0.0
```

## Troubleshooting
* **Templates not found:** check the group/project path and that the consuming project can read this project (make it internal/public, or adjust access).
* **Dependency scanning template missing on newer GitLab:** the classic template was deprecated in favor of `Jobs/Dependency-Scanning.v2.gitlab-ci.yml`, which produces SBOMs and relies on Ultimate for the vulnerability list. On Free/Premium use a scanner such as Trivy/OSV that writes a `gl-dependency-scanning-report.json`, or set `require_all_scanners: "false"`.
* **Scans don't run in MR pipelines:** use the MR-aware variants of the templates (e.g. `Jobs/SAST.latest.gitlab-ci.yml`) per your version's docs.
* **`pages` job not publishing:** check Settings > Pages and whether your version requires `pages: true` on the job.
