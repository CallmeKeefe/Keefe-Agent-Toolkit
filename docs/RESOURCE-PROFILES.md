# Resource-Aware Installation Profiles

The toolkit is designed to run on modest Windows computers as well as stronger development machines. Installing every skill, MCP server, plugin, and agent at once is neither necessary nor recommended.

## Profile A — Lightweight local development

Recommended baseline for a low-memory CPU-only Windows computer.

- A small selection of portable skills.
- One coding agent session at a time.
- Git CLI and the agent's existing GitHub integration.
- One browser automation process only when needed.
- Playwright CLI or a manually launched browser workflow for focused QA.
- No local Android emulator by default.
- No always-on background agents.
- No automatic installation of every MCP server.

Suggested starting skills:
- repo-reconnaissance
- evidence-first-research
- plan-before-build
- implementation-and-tests
- code-review
- security-review
- responsive-mobile-qa

## Profile B — Standard development workstation

- Add one or two specialist subagents for independent review.
- Add Playwright MCP when iterative browser interaction is needed.
- Add Context7 when current library documentation materially helps.
- Add project-specific GitHub, Firebase, Supabase, or Vercel integration only when the project uses that service.
- Add accessibility and performance test tooling when the project requires it.

## Profile C — Remote or high-resource environment

- Remote browser/device testing.
- Parallel specialist agents for independent tasks.
- Hosted CI for test matrices and browser coverage.
- Remote model or build workloads.
- Optional hosted services such as BrowserStack when a suitable license is available.

## Operational limits

- Start with one active agent and one browser session.
- Use parallel agents only for independent tasks with clear file ownership.
- Avoid multiple agents editing the same files.
- Do not run an Android emulator alongside several browser sessions on a low-memory machine.
- Prefer remote CI for heavy builds and test matrices.
- Close MCP servers and browser sessions that are not being used.

## Evidence labels for compatibility

Use these exact terms in compatibility reports:

- Documented — the upstream host documentation explicitly describes the capability.
- Configured — a local configuration example exists.
- Tested — a test was run and its versions, OS, commands, and result are recorded.
- Unverified — no reliable test evidence is available.

Never call a feature tested just because an example configuration was written.
