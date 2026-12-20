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

## Required next evidence

1. Run the new local static hygiene checks and scanner unit tests.
2. Run NVIDIA SkillSpector in static-only mode against all 38 skills.
3. Review all findings and document false-positive dispositions.
4. Run host discovery checks in Claude Code before claiming compatibility.
5. Create baseline/treatment evaluation cases before publishing claims that any skill improves model performance.

## Decision

**Manual review only; automated security assessment pending.** No malware-free or hallucination-free guarantee is made. This register records the exact scope and limitations so contributors do not mistake a source read for a complete security audit.
