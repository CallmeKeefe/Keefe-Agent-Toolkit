---
name: project-readiness
description: Orchestrate end-to-end product and engineering readiness for new or existing software projects, from PRD and design system through cross-platform UX, security, privacy, infrastructure, testing, and release evidence.
---

# Project Readiness

## Purpose

Use this skill when a user asks to start a project, prepare an existing product for real-world testing, conduct a comprehensive readiness audit, or coordinate a substantial release. This is an orchestration skill: select relevant specialist skills and workflows instead of duplicating every specialist procedure.

## 1. Establish the project contract

1. Inspect repository instructions, branch, working tree, existing architecture, decisions, issues, and deployment state before proposing edits.
2. Identify the primary user, problem, pain, current workaround, value proposition, and ideal customer/user profile (ICP). Separate evidence from assumptions; do not invent interviews, demand, metrics, or validation.
3. Produce or update a Markdown PRD before substantial implementation. Include problem, user segments, user journeys, value, scope, non-goals, requirements, risks, acceptance criteria, launch measures, and open decisions.
4. Create or update the project agent instructions (for example `CLAUDE.md`, `AGENTS.md`, or host equivalent) with architecture, commands, conventions, approved decisions, security boundaries, and handoff expectations.
5. Define brand direction, design references, design tokens, component rules, typography, motion, and interaction principles. Lock a justified technology stack and folder architecture; record alternatives and trade-offs in ADRs.
6. Establish `.gitignore`, secret handling, environment-variable templates without values, staging/production separation, professional README, licensing/provenance records, and a small task backlog.
7. Explicitly define what will not be built in this release.

## 2. Route work intelligently

- Read project-specific instructions first. Select only the relevant skills from this toolkit.
- Use one lead orchestrator and a dependency-aware task list with stable IDs, owners, dependencies, exact write scopes, acceptance criteria, and validation evidence.
- Delegate independent research and audits in parallel: product/student usability, UX/design, frontend, backend/API, data/database, authentication/authorization, infrastructure/deployment, accessibility, and defensive security.
- Default to two concurrent workers; use up to three when tasks are independent and the host, quota, and machine support it. Never target arbitrary agent counts or use 1,000 agents. Scale only when coordination cost is justified.
- Keep research and review agents read-only. Give implementation agents disjoint files or separate worktrees. Never allow concurrent writers to share a worktree or edit the same file.
- Require concise worker reports: task ID, scope, findings, files, evidence, tests, risks, and status. The lead verifies claims against repository state and actual outputs.
- Use a task list for multi-step work; use a compact status summary for short work. Record blocked tasks rather than hiding them.

## 3. Product, design, and user testing

Review the product as its intended users, including students where relevant. Test first-run experience, onboarding, navigation, primary tasks, empty/loading/error/offline states, forms, recovery, and completion paths.

Audit:
- Value proposition, ICP, user pain, product scope, measurable outcomes, and unsupported claims.
- Information architecture, content clarity, interaction consistency, feedback, undo/recovery, and a clear primary call to action.
- Responsive behavior and real workflows on web, Windows, macOS, Linux, Android, and iOS where those platforms are claimed. Distinguish native applications, PWA, responsive web, and desktop wrappers; do not claim native support without an actual build and device test.
- Accessibility: semantic structure, keyboard navigation, focus visibility, screen-reader names, accessible errors, reduced motion, alt text, and measured contrast.
- Design quality using observed references, not imitation. Possible creative references include tap-and-hold interactions, story-like or taped-up scroll compositions, particle forests, record sleeves, comic character paths, poster/timeline layouts, water/floor effects, galleries, silhouettes, film spotlights, reveal transitions, and sci-fi art-book presentation. Select only motifs that support the product and performance budget.
- Brand consistency, design tokens, responsive images/audio, loading performance, metadata, social previews, favicon, sitemap, robots.txt, custom 404, broken links, and form validation/spam protection.

Do not use visual spectacle to obscure usability, accessibility, or performance.

## 4. Application architecture and security

Audit frontend, API, backend logic, database, storage, authentication, authorization, infrastructure, deployment, and integrations as one system. Map assets, data flows, trust boundaries, roles, and sensitive operations.

Review:
- Server-side authentication and authorization on every protected operation; deny by default and enforce ownership/tenant boundaries.
- Database grants and Row Level Security (RLS) where supported. Test policies as anonymous, authenticated, owner, non-owner, and privileged roles. A public/anonymous client key is acceptable only when the provider explicitly designs it for public use and all required server controls/RLS are correct; service-role and administrative secrets stay server-side.
- Parameterized queries, schema validation, output encoding, safe error responses, upload type/size limits, and prevention of field/role/ownership tampering.
- Vetted identity providers and cryptographic libraries. Never invent encryption, password hashing, token formats, or cryptographic protocols. Prefer Argon2id or provider-managed password storage where applicable; never store plaintext passwords.
- OAuth/OIDC state, nonce, PKCE, redirect allowlists, verified-email account linking, duplicate identity prevention, email verification, reset-token single use/expiry, safe account recovery, MFA/passkeys where appropriate, session rotation, expiry, revocation, secure cookies, and CSRF protections.
- Login abuse controls using progressive throttling, per-account and per-network limits, risk signals, and bot challenges where justified. Avoid permanent hard lockouts that let attackers deny service to a victim. A starting policy to evaluate is escalating delay after repeated failures and a challenge after roughly five failures in a short window; tune against provider guidance and abuse telemetry. Use generic responses to resist account enumeration.
- Secrets scanning, dependency and license review, secure CI/CD permissions, pinned/reviewed actions, artifact provenance, HTTPS, CORS, CSP, HSTS, X-Content-Type-Options, frame protection, Referrer-Policy, Permissions-Policy, and other context-appropriate headers.
- Threat modeling and a defensive blue-team review of detection, alerting, incident response, credential rotation, backup, restore, availability, and recovery.

Never promise zero vulnerabilities. Report scan scope, false-positive handling, residual risk, and untested areas.

## 5. Privacy, legal, and trust

- Inventory personal data and third-party SDKs. Collect only what the product needs; document purpose, lawful basis where applicable, retention, processors, transfers, deletion, and access paths.
- Review privacy policy, terms, cookie policy, consent controls where required, age-appropriate design and child-data obligations where relevant, data deletion/export requests, and email unsubscribe flows for marketing email.
- Do not add analytics or tracking by default. If analytics are explicitly approved, define minimal events, consent/legal requirements, retention, and opt-out before implementation.
- Avoid dark patterns, hidden fees, fake reviews, deceptive consent, and unsupported claims.
- Check licenses and permissions for fonts, images, audio, datasets, icons, and third-party content.
- Treat legal templates as drafts requiring jurisdiction-specific review, not a guarantee against liability.

## 6. Operations and delivery

Review database/storage choice, migrations, backups, caching and invalidation, CDN, compute, load balancing, scaling limits, queues, rate limits, observability, error tracking, structured logs, privacy-safe metrics, alerting, availability, and recovery objectives. Do not add telemetry that violates project privacy decisions.

Separate local, preview, staging, and production. Keep credentials in an approved secret manager or deployment environment, never in source or client bundles. Test migrations and restore procedures in isolated environments.

Build a verification matrix covering unit, integration, contract, E2E, browser/device, accessibility, performance, security, and manual user testing. Record platform, browser/device, version, environment, commands, results, and gaps. Test both success and failure paths.

## 7. PR and release discipline

1. Break work into small reviewable tasks and commits.
2. Run relevant lint, typecheck, tests, build, dependency/security scans, secret scans, and browser/device checks.
3. Conduct an independent code/security/UX review.
4. Open a PR with scope, decisions, screenshots where appropriate, test evidence, risk, and rollback.
5. Merge only with explicit user authorization, independent review, required checks passing, and the expected head SHA unchanged.
6. Never deploy, change DNS/billing, enable paid services, migrate production data, or alter production permissions without explicit approval.
7. Provide a factual release-readiness report distinguishing implemented, verified, partially verified, blocked, and deferred.

## Required outputs

- PRD and acceptance criteria.
- Project instructions and architecture/ADR updates.
- Design/brand system and platform support matrix.
- Task graph with owners and dependencies.
- Product/UX and technical audit findings.
- Threat model and privacy/data-flow summary.
- Test matrix with reproducible evidence.
- Deployment/operations and recovery plan.
- PR summary, unresolved risks, and approval gates.

## Guardrails

- Project-specific decisions override generic checklists. Never silently activate a deferred feature.
- Do not expose user data, developer data, credentials, API keys, private logs, or secrets in source, browser bundles, screenshots, reports, or prompts.
- Never claim a platform, security control, deployment, or test is complete without direct evidence.
- Preserve truthful Git authorship and AI-use disclosures. Never add `Co-Authored-By: Claude Code <noreply@anthropic.com>`; do not rewrite history or force-push without explicit authorization.
- A skill is guidance, not an enforcement boundary. Enforce permissions in the host, repository, infrastructure, and service configuration.
