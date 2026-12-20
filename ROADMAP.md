# Roadmap

## Foundation — repository created

- [x] Public GitHub repository created
- [x] Canonical skills library and portable role prompts
- [x] Source and license register
- [x] Security and provenance rules
- [x] MCP examples without credentials
- [x] Basic metadata validation
- [x] Ecosystem discovery catalog and resource profiles
- [x] Integration decision matrix
- [x] GitHub Actions skill metadata validation

## Skill trust and contributor readiness

- [x] Add repository-specific static skill hygiene scanner.
- [x] Add scanner unit tests and stronger metadata validation.
- [x] Add NVIDIA SkillSpector static-only scan to CI at a pinned package version.
- [x] Retain scan reports as workflow artifacts.
- [x] Add contributor onboarding, PR template, skill proposal form, and code of conduct.
- [x] Add skill evaluation guidance and template.
- [x] Verify the new trust workflow succeeds on GitHub Actions (run 50622947430).
- [x] Review scanner findings and disposition the initial wording-related false positives; final scan reported zero issues.
- [ ] Run baseline/treatment evaluations for skills before publishing benchmark claims.

## Application security expansion

- [x] Add 12 defensive application-security and AI-security skills.
- [x] Add a security skill map and community contribution issue forms.
- [x] Add a private vulnerability reporting policy and public-issue safety guidance.
- [x] Add OSV-Scanner scheduled/PR dependency scanning and Dependabot update configuration.
- [x] Add initial evaluation cases for the 12 new security skills; baseline/treatment evaluation remains pending.
- [x] Verify OSV-Scanner run: 77 pinned Python packages in `requirements.txt`, no issues found, `fail-on-vuln: true`.
- [x] Run SkillSpector and local static checks: 50/50 SkillSpector reports had zero issues; local scanner covered 51 files with no findings.
- [x] Pin the resolved CI scanner dependency set (77 packages) and add a `pip check` consistency step.
- [x] Record OSV coverage: 77 packages from `requirements.txt` (PyPI); this does not claim coverage of every possible ecosystem.
- [ ] Add CodeQL/code scanning and secret-scanning coverage after checking repository feature availability.

## Compatibility and quality milestones

- [ ] Verify skill discovery in Claude Code on Windows.
- [ ] Verify skill discovery in Cline.
- [ ] Verify Codex and GitHub Copilot skill discovery.
- [ ] Verify OpenCode and Antigravity compatibility before claiming support.
- [ ] Test Playwright CLI or MCP in one browser session.
- [ ] Test Chrome DevTools MCP with an isolated browser profile.
- [ ] Test GitHub MCP with read-only permissions first.
- [ ] Verify Linear remote MCP authorization with a test workspace.
- [ ] Record DevSwarm compatibility (currently unverified).
- [ ] Add Markdown linting and link checking to CI.
- [ ] Add host-native plugin packaging only after validating the format.
- [ ] Add physical Android device QA instructions after testing the actual device workflow.
- [ ] Review selected upstream skills individually before considering any vendoring.

## Explicitly deferred

- Automatic installation of third-party plugins.
- Automatic production deployment.
- Android emulator setup on low-resource hardware.
- Broad multi-agent parallel execution.
- Copying large upstream skill or MCP collections without file-level provenance and license review.
