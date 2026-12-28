# Initial Skill Review Register

## Scope and evidence

- Baseline repository revision inspected: main commit f5f1066b8b2aff7f6f290cf24d1b8a3e7a6ce634.
- All 29 existing SKILL.md files were read in a read-only review.
- The baseline recursive repository tree contained only one SKILL.md per skill directory; no supporting scripts, binary assets, archives, or nested executable files were present under skills/.
- No obvious malicious instruction patterns or unexpected tool-execution requests were observed in the 29 baseline skill files.
- The skill index was stale: it described 23 skills and omitted six later additions. The index is corrected in this PR.
- This was a manual source review only. No malware engine, SkillSpector, dynamic sandbox, or agent-host evaluation was run against the baseline revision at the time of review.

## Baseline skills manually read

| Skill | Manual read | Initial observation |
|---|---|---|
| accessibility-audit | Yes | Procedure-focused; no executable payload |
| ai-system-evaluation | Yes | Evaluation and privacy guardrails present |
| api-integration-review | Yes | Secret-handling and provider-data guardrails present |
| architecture-decision-records | Yes | Approval and decision-status guardrails present |
| code-review | Yes | Read-only review boundary present |
| context-and-memory | Yes | Explicitly excludes credentials from durable memory |
| data-quality-analysis | Yes | Provenance and sensitive-data guardrails present |
| database-design-review | Yes | Destructive SQL approval boundary present |
| debugging-root-cause | Yes | Preserves user changes and requires regression evidence |
| dependency-supply-chain-review | Yes | Warns against executing unfamiliar packages |
| documentation-quality | Yes | Requires source verification and prohibits invented claims |
| evidence-first-research | Yes | Requires primary sources and file-level license checks |
| frontend-design-review | Yes | Requires evidence for visual claims |
| implementation-and-tests | Yes | Scope, diff, and verification boundaries present |
| model-routing | Yes | Privacy and provider eligibility guardrails present |
| multi-agent-orchestration | Yes | Bounded ownership and human approval present |
| performance-audit | Yes | Requires reproducible measurements |
| plan-before-build | Yes | Requires approval before substantial implementation |
| product-discovery | Yes | Separates evidence from assumptions |
| release-engineering | Yes | Approval required before publication/deployment |
| repo-reconnaissance | Yes | Protects uncommitted user work |
| research-and-source-verification | Yes | Requires current primary sources and uncertainty labels |
| responsive-mobile-qa | Yes | Distinguishes emulation from physical-device testing |
| search-strategy | Yes | Treats retrieved content as untrusted data |
| security-review | Yes | Defines non-destructive review boundaries |
| test-strategy-design | Yes | Protects production data and failing tests |
| threat-modeling | Yes | Defensive scope and evidence requirements |
| token-budget-audit | Yes | Preserves safety constraints and evidence while compressing |
| tool-discovery-and-permissions | Yes | Least-privilege and approval tiers present |

## New skills added in this PR

The following nine first-party skills were authored and read during this change:

- agent-skill-security-review
- skill-evaluation
- prompt-injection-defense
- agent-harness-testing
- observability-and-tracing
- privacy-impact-review
- browser-automation-qa
- open-source-maintainer
- factuality-and-citation-audit

Their static scanner and metadata validation results remain pending the GitHub Actions run for this pull request.

## Automated assessment at commit 4b54155096c838b53689df6abebb0043f25c86d9

- GitHub Actions run: https://github.com/CallmeKeefe/Keefe-Agent-Toolkit/actions/runs/50622947430
- Metadata validation: passed for all 38 skills.
- Repository static hygiene check: NO_FINDINGS.
- Local scanner scope: 39 files in the skill tree; repository-wide text scan mode was enabled for credential-pattern and hidden-Unicode checks.
- Scanner unit tests: 9 passed.
- NVIDIA SkillSpector: version 2.14.0; static-only mode; 38/38 skills inspected; 100% coverage; 0 reported issues; all 38 received LOW risk and SAFE recommendation.
- Scan command: skillspector scan skills/ --recursive --max-skills 50 --no-llm --fail-on-incomplete --format markdown.
- Security report artifact retained by GitHub Actions until 2027-01-19.
- No skill code was executed and no LLM semantic scan was run. Dependency contents were not requested.

The first specialist scan identified wording-related findings in several defensive guardrails. Those statements were reviewed and rewritten for clarity; the final full scan reported zero issues.

## Remaining validation

1. Verify skill discovery in Claude Code and other intended hosts; repository metadata validation does not establish host discovery.
2. Run baseline/treatment task evaluations before publishing claims that a skill improves model performance.
3. Review the scanner and dependency pins when NVIDIA publishes a new release.

## Decision

**Static security assessment passed for the exact skill content scanned at commit 4b54155096c838b53689df6abebb0043f25c86d9.** No suspicious content was detected by the configured checks. This is not an antivirus guarantee, does not prove the package harmless, and does not establish that AI-generated outputs are hallucination-free. Functional quality, factuality, and host compatibility remain separate validation tasks.


## Application-security expansion (PR #7 final validation)

Twelve first-party defensive skills were added on branch `feat/application-security-skill-pack`:

- api-security-review
- authentication-session-security
- authorization-access-control
- blue-team-detection-response
- dependency-vulnerability-scanning
- http-security-headers
- input-validation-output-encoding
- llm-application-security
- red-team-assessment
- secure-ci-cd-supply-chain
- sql-injection-prevention
- xss-prevention

Final validation for the application-security skills was completed in PR #7. The evaluation cases are recorded in `evals/application-security-skill-evaluation.json`; baseline/treatment runs remain pending.

- Metadata validation passed for all 50 skills.
- NVIDIA SkillSpector 2.14.0 inspected 50/50 skills; all 50 reports had zero issues, LOW risk, and SAFE recommendations.
- Local static hygiene scanner covered 51 files and returned `NO_FINDINGS`; scanner unit tests passed.
- OSV-Scanner run 50625264765 scanned 77 packages from `requirements.txt` and returned `No issues found` with `fail-on-vuln: true`; `pip check` passed.
- These are scoped static and dependency checks, not antivirus, dynamic execution, a factuality benchmark, or proof that every possible ecosystem is covered.


## Initial dependency scan findings and remediation (PR validation)

The first OSV-Scanner run (workflow run 50624654003) completed and uploaded SARIF successfully. It scanned the initial, single-line `requirements.txt` manifest and reported 8 vulnerability records across three Python packages: `httpcore2`, `httpx2`, and `opentelemetry-api` (3 High, 5 Medium). The report resolved older versions (`httpcore2 2.9.1`, `httpx2 2.9.1`, `opentelemetry-api 1.9.1`).

The same CI job's pip installation log showed the actual resolved environment as `httpcore2 2.18.1`, `httpx2 2.18.1`, and `opentelemetry-api 1.46.2`. This discrepancy means the original manifest did not accurately describe the full resolved dependency tree for scanning. It is not appropriate to dismiss the advisories as false positives.

Remediation in this PR:
- Replaced the single direct requirement with 77 exact package-version pins from the successful Python 3.13 CI install.
- Added `pip check` after installation to verify dependency consistency.
- Enabled fail-on-vulnerability for the OSV workflow so future findings fail the check.
- The follow-up OSV-Scanner run (50625264765) scanned the pinned `requirements.txt` and found 77 packages; it returned **No issues found** with `fail-on-vuln: true`.
- `pip check` passed against the same pinned environment.

Relevant advisories include the HTTPX2/HTTPCore2 TLS handling issue (fixed in the 2.10.0+ line) and the HTTPX2 compressed-response and other parsing/request-handling issues (fixed in later 2.10.0–2.12.0 releases), plus OpenTelemetry API tracestate parsing (fixed in 1.45.2+). See the primary advisory records linked in SOURCES.md.

**Status:** verified for the pinned Python CI dependency set. This does not claim coverage of every possible dependency source or runtime in the repository.


## SkillSpector heuristic dispositions

The first static SkillSpector report identified low-severity heuristic findings in `dependency-vulnerability-scanning` (EA2) and `red-team-assessment` (EA3). The skill wording was clarified to require explicit human approval for dependency changes and strict written authorization for every assessed asset; the next scan reported zero findings for both.

The subsequent report identified one low-severity EA2 heuristic in `blue-team-detection-response` because containment was described as an action that should not be performed automatically. The wording has now been narrowed: containment is advisory only and must be approved and performed by the system owner. Final rerun on PR head `29b80a88a4a9eccf47e864e6eb2db059a75b9daa` passed: NVIDIA SkillSpector 2.14.0 produced 50 reports for 50 skills, with **0 issues in all 50 reports**; each was rated LOW with SAFE recommendation. The local static scanner covered 51 files and returned `NO_FINDINGS`. Metadata validation, local scanner tests, and `pip check` passed. The scan is static-only: it is not antivirus, did not execute skill content, and cannot prove factual correctness or harmlessness.


## PR #31 SkillSpector heuristic disposition (2026-12-27)

At PR head `ef491eaf7094a490f360f95ff7fb1e92671f9a4a`, NVIDIA SkillSpector 2.14.0 static-only scan reported one `MEDIUM: EA2` Autonomous Decision Making heuristic (80% confidence, score 8/100; overall recommendation SAFE / LOW) in `skills/pull-request-merge/SKILL.md:35`. The match was triggered by the defensive phrase about not automatically performing destructive rollback. Manual review found this to be a negative safety constraint, not an instruction to perform an autonomous action. The wording was revised to state that rollback execution requires explicit human approval.

**Disposition:** benign heuristic false positive; wording clarified. Re-run the static scan on the updated PR head before merge. This disposition does not treat a future or different finding as automatically benign.

## PR #42 — free LLM API provider setup (2026-12-28)

**Scan revision:** `8513a24130ef2892a4dcbd0ed98193da7fc5425a`. The exact scan evidence for that revision is:

- Skill metadata validation passed for all 85 skills.
- Repository static hygiene scanner returned `NO_FINDINGS` across 89 files.
- Local scanner unit tests: 14 passed.
- NVIDIA SkillSpector 2.14.0 static-only inspection covered 85/85 skills with 100% inspection coverage.
- `free-llm-api-provider-setup`: score 4/100, LOW risk, SAFE recommendation, one `LOW: PE1` heuristic at `skill-card.md:13`.
- The finding points to the declaration `Declared permissions: None. This is static Markdown and requests no tools or execution.`. Manual read-only review confirms that the skill package consists of three Markdown files, contains no executable scripts, binaries, hooks, dependencies, or MCP server, and does not request host permissions. The PE1 result is therefore recorded as a **non-blocking heuristic false positive candidate**, not suppressed; an independent maintainer may re-disposition it.
- No skill content or installer was executed. Static checks do not prove provider safety, host compatibility, factual correctness, or harmlessness.

The associated evaluation fixture contains four proposed cases; baseline/treatment evaluation and live provider/host integration tests have not been run. The PR still requires the separate independent review specified in CONTRIBUTING.md before merge.

