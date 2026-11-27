# Demo script (10 minutes)

1. **Architecture** - show the two repos: `ci-templates` (tagged `v1.0.0`) and `demo-app` (6 `include` entries).
2. **Failing pipeline on main** - show all jobs; point at `security-gate` failing and `gate-summary.txt`.
3. **Per-scanner evidence**
   - SAST: SQL injection, command injection, MD5, yaml.load, debug=True
   - SCA: Flask/Jinja2/PyYAML/requests CVEs
   - Secrets: AWS key + GitHub token
   - Container: CVEs from `python:3.8`
4. **Merge request** - create a branch, open an MR, show the security widget and that merge is blocked ("Pipelines must succeed").
5. **Fix** - on a branch: remove secrets, bump dependencies, switch to `python:3.12-slim`, parametrize the SQL query, remove `shell=True`. Pipeline turns green, MR merges.
6. **Exception flow** - add a CVE to `.security-exceptions`, show the gate honoring it.
7. **Reporting** - open the Pages HTML report, `security-summary.md`, and (Ultimate) Vulnerability Report / Security Dashboard.
8. **Reusability** - show a second project using the templates with ~10 lines of YAML and a different `severity_threshold`.
9. **Governance (Ultimate)** - show `policies/merge-request-approval-policy.yml` applied.

## Evidence checklist (screenshots)
- [ ] Failing gate job log
- [ ] Each scanner's JSON artifact
- [ ] MR widget + blocked merge
- [ ] Green pipeline after fixes
- [ ] HTML report
- [ ] Second project using templates
