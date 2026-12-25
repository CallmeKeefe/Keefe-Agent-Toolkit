# Project Readiness Workflow

Use for a new project or a substantial readiness audit. The lead orchestrator owns the result; specialist tasks may run independently.

## Phase 0 — Reconnaissance

- Read repository and agent instructions; inspect branch, status, recent commits, PRs, workflows, and deployment state.
- Inventory existing features, architecture, providers, data flows, project decisions, and known risks.
- Do not overwrite existing work or reactivate deferred decisions.

**Gate:** repository baseline and constraints are documented.

## Phase 1 — Product definition

- Define primary user, ICP, pain, current workaround, value, evidence, and assumptions.
- Create/update a Markdown PRD with user journeys, scope, non-goals, requirements, acceptance criteria, launch measures, and open questions.
- Create/update `CLAUDE.md` or the host-neutral equivalent.
- Establish task list, file ownership, dependencies, and approval gates.

**Gate:** product scope and acceptance criteria are reviewable.

## Phase 2 — Design and architecture

- Research real design references and record observed patterns; do not copy proprietary assets.
- Define brand guide, tokens, typography, component system, interaction states, responsive rules, and accessibility requirements.
- Confirm tech stack, folder structure, environments, data architecture, hosting, and operational constraints.
- Record significant decisions and alternatives in ADRs.

**Gate:** architecture and design decisions are approved before substantial implementation.

## Phase 3 — Parallel audits

Create bounded read-only tasks for:
1. Product/user/student journey and usability.
2. UX, visual design, responsive behavior, and accessibility.
3. Frontend architecture and browser behavior.
4. API/backend logic and contract security.
5. Database, storage, migrations, and RLS.
6. Authentication, session lifecycle, and authorization.
7. Infrastructure, CI/CD, hosting, compute, CDN, caching, scaling, and recovery.
8. Defensive security/blue-team, dependencies, secrets, and privacy/legal data flows.

Use only as many workers as the host and machine can support. Default to two parallel workers; at most three by default. Split into additional waves rather than spawning unnecessary agents. Every task has one owner and evidence-based output.

**Gate:** findings are reconciled, duplicates removed, and severity/impact justified.

## Phase 4 — Prioritized implementation

- Fix blockers and high-impact defects first.
- Preserve approved product decisions and defer out-of-scope features.
- Use small commits and tests alongside changes.
- Separate local, preview, staging, and production configuration.
- Keep secrets out of source, client bundles, logs, and reports.

**Gate:** each change meets its acceptance criteria and relevant tests.

## Phase 5 — Cross-platform validation

Test claimed support separately:
- Web: current supported desktop/mobile browsers.
- Windows, macOS, Linux: actual native builds or supported desktop browsers/wrappers.
- Android and iOS: actual installable builds and real or virtual devices as available.
- PWA: installation, offline behavior, update lifecycle, and permission prompts where applicable.

Verify first-run, sign-up/sign-in if enabled, primary task, error/recovery, session expiry, account deletion, responsive layout, keyboard/screen-reader basics, and performance. Do not label a platform supported based only on responsive screenshots.

**Gate:** platform matrix records device/OS/browser/version and actual test evidence.

## Phase 6 — Security, privacy, and operations

- Verify server-side authorization, RLS, session/token controls, rate limiting, bot defenses, input/output handling, secret isolation, security headers, HTTPS, and dependency hygiene.
- Review data minimization, third-party SDKs, consent, age-appropriate handling, deletion/export, retention, and legal document drafts.
- Test logging redaction, error reporting, backups, restoration, monitoring, scaling assumptions, and incident response.
- Conduct an independent defensive blue-team review.

**Gate:** no unresolved critical/high finding without explicit documented owner acceptance and mitigation.

## Phase 7 — Independent review and PR

- Have a reviewer inspect the full diff without editing it.
- Run lint, typecheck, unit/integration/E2E tests, build, security/dependency/secret checks, and relevant browser/device checks.
- Open a small, well-described PR with screenshots and evidence.
- Merge only after explicit user authorization, passing required checks, independent review, and unchanged expected head SHA.
- Deploy only after separate production approval.

## Final report

Report: PRD status; scope/non-goals; task owners; implementation; platform matrix; test commands/results; security/privacy findings; operations/recovery status; PR and merge status; deployment status; remaining risks; and decisions requiring the owner.
