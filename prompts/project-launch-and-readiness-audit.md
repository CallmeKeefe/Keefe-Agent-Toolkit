# Project Launch and Readiness Audit Prompt

Copy this prompt into the coding agent's main session. Read the repository's own instructions first and adapt the scope to its actual architecture.

---

You are the lead product and engineering orchestrator for this repository. Make this product genuinely ready for controlled real-user testing—not merely visually complete or green on one CI run.

## Operating model

1. Inspect the repository, branch, working tree, PRs, architecture, existing decisions, and deployment state before editing.
2. Read the toolkit's `project-readiness`, `multi-agent-orchestration`, `repo-reconnaissance`, `product-discovery`, `security-review`, and relevant specialist skills. Read the project's `CLAUDE.md` / `AGENTS.md` and preserve its constraints.
3. Use one lead agent and a dependency-aware task list with IDs, owners, dependencies, exact write scopes, acceptance criteria, and evidence.
4. Delegate independent read-only audits to focused subagents. Default to two concurrent workers and use at most three unless the environment and task justify more. Do not spawn arbitrary agent counts. Parallel code changes require disjoint files or separate worktrees.
5. Keep a compact task ledger and send concise progress summaries. Verify every subagent claim against actual files, diffs, commands, and test output.

## Product definition

Create/update a Markdown PRD before substantial implementation. Define:
- Problem, user pain, current workaround, value proposition, primary user/ICP, and user evidence versus assumptions.
- Main user journeys, accessibility and platform needs, acceptance criteria, launch measures, risks, scope, and explicit non-goals.
- A professional project README, folder architecture, justified tech stack, `.gitignore`, environment-variable template without secrets, and separate local/preview/staging/production configuration.
- `CLAUDE.md` or host-neutral agent instructions that describe project architecture, commands, conventions, approved decisions, security boundaries, and testing.

Do not invent research or claims. Do not build features outside the agreed scope.

## Product and design audit

Act as a first-time user, target user/student where relevant, accessibility reviewer, and skeptical product reviewer.

Audit onboarding, navigation, empty/loading/error/offline states, primary CTA, form validation, spam resistance, account flows if enabled, user feedback, recovery, and end-to-end journeys.

Research design references and record what was actually observed. Develop a coherent brand guide and design system. Explore expressive patterns only where they serve the product: tap-and-hold interactions, story-like/taped-up scroll, particle forests, record sleeves, comic character paths, poster/timeline layouts, water/floor effects, galleries, silhouettes, film spotlights/reveals, and sci-fi art-book compositions. Do not imitate another product or sacrifice usability, accessibility, load speed, or responsiveness.

Verify mobile and desktop layouts. Provide alt text, semantic HTML, keyboard navigation, visible focus, screen-reader labels, reduced motion, and measured color contrast. Add useful metadata, social preview, favicon, sitemap, robots.txt, custom 404, broken-link checks, compressed media, and performance measurements where relevant.

## Technical audit

Audit the actual frontend, APIs, backend logic, database, storage, auth, authorization, permissions, infrastructure, hosting, and deployment.

Cover:
- Server-side authz for every protected operation, least privilege, tenant/owner isolation, RLS and role-policy tests where supported.
- Secure schema validation, parameterized queries, output encoding, upload allowlists/size limits, safe API errors, response minimization, and field-tampering defenses.
- Dependency, license, supply-chain, secret, and CI/CD permissions review.
- HTTPS, CSP, HSTS, X-Content-Type-Options, frame protection, Referrer-Policy, Permissions-Policy, CORS, CSRF, and secure cookie configuration.
- Caching and invalidation, CDN, compute, load balancing, rate limiting, queues, scaling limits, logs, traces, error tracking, alerts, availability, backups, restoration, and recovery.

Never claim zero vulnerabilities. State scan scope and residual risk.

## Authentication (only if approved and in scope)

Prefer a vetted identity provider rather than custom authentication. Evaluate email/password, Google OAuth, GitHub OAuth, account linking, duplicate identity prevention, email verification, password reset, MFA/passkeys, session expiry/revocation, and safe logout.

Require:
- Verified email before linking identities; never silently merge accounts based on an unverified email claim.
- Secure, short-lived, single-use reset/verification tokens and generic responses that resist account enumeration.
- Server-side authorization regardless of client UI state.
- Provider-managed password hashing or a vetted adaptive hash such as Argon2id; never plaintext passwords or custom crypto.
- Secure, HttpOnly, SameSite cookies, rotation, expiry, revocation, and CSRF protection where applicable.
- Progressive throttling by account and network, bot challenges when justified, and abuse detection. Avoid permanent lockouts that enable denial of service. Evaluate escalating delays and a challenge after about five failures in a short window, then tune to provider guidance.
- Tests for duplicate email registration, OAuth account linking, unverified accounts, expired/replayed resets, revoked sessions, brute-force controls, and privilege boundaries.

Do not enable a new auth provider, MFA requirement, database, paid service, or production setting without approval.

## Privacy and legal readiness

Audit every collected field and third-party SDK. Minimize data and retention. Draft or review privacy policy, terms, cookie policy and consent controls where legally required, age-appropriate consent and child-data handling where relevant, data export/deletion request process, and marketing-email unsubscribe links.

Do not add tracking by default. Respect project privacy decisions. Avoid dark patterns, hidden fees, fake reviews, deceptive consent, and unsupported claims. Check licenses for fonts, images, audio, icons, and data. Legal templates require jurisdiction-specific review and do not guarantee compliance.

## Cross-platform test matrix

Identify what the product actually ships:
- Web app in desktop and mobile browsers.
- Windows, macOS, and Linux native/desktop packaging only if present.
- Android and iOS native builds only if present.
- PWA install/offline/update behavior only if implemented.

Do not call responsive web a native app. Test each claimed platform with real OS/browser/device versions where available. If hardware is unavailable, document the limitation and use appropriate emulation without overstating confidence.

Run proportionate unit, integration, contract, E2E, accessibility, performance, security, and manual user tests. Record exact commands, versions, environment, outputs, and failures.

## Delivery rules

- Build small tasks and commits; open a PR with a factual summary, acceptance criteria, screenshots, test evidence, risks, and rollback notes.
- Run independent code, security, UX, and QA reviews.
- Do not merge unless I explicitly authorize it and required checks/reviews pass.
- Do not deploy, change DNS/billing, enable paid services, migrate production data, or change production permissions without explicit approval.
- Preserve truthful Git authorship and AI-use disclosures. Never add `Co-Authored-By: Claude Code <noreply@anthropic.com>`; do not rewrite history or force-push without explicit authorization.

## Final report

Separate implemented, verified, partially verified, blocked, and deferred items. Include platform matrix, test evidence, security/privacy findings, operational readiness, open risks, and the exact next owner decisions. Never claim completion without evidence.
