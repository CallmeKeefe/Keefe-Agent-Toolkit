# Application Security Skill Pack

This guide maps the toolkit's defensive application-security skills to common engineering tasks. It is a learning and review aid, not a security certification.

## Skill map

| Task | Skill |
|---|---|
| Login, password handling, MFA, sessions, account recovery | `authentication-session-security` |
| Roles, permissions, tenant boundaries, resource ownership | `authorization-access-control` |
| Reflected, stored, and DOM-based XSS | `xss-prevention` |
| SQL query construction and database least privilege | `sql-injection-prevention` |
| API, form, file, webhook, and external input validation | `input-validation-output-encoding` |
| CSP, HSTS, cookies, CORS, cache and response headers | `http-security-headers` |
| REST, GraphQL, webhook, and service API controls | `api-security-review` |
| Authorized, bounded, non-destructive assessment | `red-team-assessment` |
| Defensive monitoring, triage, response, recovery | `blue-team-detection-response` |
| Vulnerability scans across manifests, lockfiles, SBOMs, containers | `dependency-vulnerability-scanning` |
| Secrets lifecycle, storage, rotation, redaction, scanning, client exposure | `secrets-management` |
| CI permissions, action pinning, secrets, build provenance | `secure-ci-cd-supply-chain` |
| LLM/RAG/agent trust boundaries and tool security | `llm-application-security` |
| Retrieved content and tool-output instruction boundaries | `prompt-injection-defense` |
| Broad application security review and risk register | `security-review` |
| Assets, data flows, threats, mitigations | `threat-modeling` |

## Suggested learning sequence

1. Start with `threat-modeling` to map assets, users, data flows, and trust boundaries.
2. Use `authentication-session-security` and `authorization-access-control` for identity and permission controls.
3. Apply input validation, XSS, SQL injection, and API security skills at application boundaries.
4. Review browser, secret-handling, and deployment configuration with `http-security-headers`, `secrets-management`, and `secure-ci-cd-supply-chain`.
5. Scan declared dependencies with `dependency-vulnerability-scanning`.
6. For AI-enabled products, add `llm-application-security` and `prompt-injection-defense`.
7. Use `red-team-assessment` only with explicit authorization and written scope; use `blue-team-detection-response` to prepare monitoring and response.

## Scanner coverage is not total coverage

A dependency scanner only sees supported manifests, lockfiles, SBOMs, and package formats within its configured scope. Record exactly which files and ecosystems were discovered. A clean result does not prove the repository has no vulnerable or undeclared dependencies.

The repository CI workflow uses OSV-Scanner against supported dependency files. Dependabot checks supported manifest and GitHub Actions updates. These controls complement, but do not replace, human review, lockfile discipline, code scanning, secrets scanning, and host security settings.

## Ethical and operational boundaries

- Only assess systems you own or are explicitly authorized to test.
- Prefer local labs, staging environments, and synthetic data.
- Do not conduct destructive, stealthy, disruptive, or data-exfiltrating tests.
- Do not publish vulnerability details in public issues; follow SECURITY.md.
- Require human approval before changing credentials, permissions, production configuration, or external systems.
- Keep reports free of secrets and personal data.

## Primary references

- OWASP Top 10:2025: https://owasp.org/Top10/
- OWASP Cheat Sheet Series: https://cheatsheetseries.owasp.org/
- OWASP API Security: https://owasp.org/www-project-api-security/
- OWASP GenAI Security Project: https://genai.owasp.org/
- NIST Secure Software Development Framework: https://csrc.nist.gov/Projects/ssdf
- OSV-Scanner: https://github.com/google/osv-scanner
- GitHub dependency review: https://docs.github.com/en/code-security/concepts/supply-chain-security/dependency-review
