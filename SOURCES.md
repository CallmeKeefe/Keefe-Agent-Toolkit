# Sources, Attribution, and License Register

Last reviewed: **2026-12-20**. The license revision SHAs below identify the exact root LICENSE blobs inspected through the GitHub repository integration. They are not immutable release pins for the whole project. Re-check the exact file, commit, nested licenses, and dependencies before redistributing any upstream material.

## AI behavior, critical-thinking, and crisis-support references (checked 2026-12-28)

| Source | Use | Evidence and limitations |
|---|---|---|
| [Sharma et al., Towards Understanding Sycophancy in Language Models, ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/file/0105f7972202c1d4fb817da9f21a9663-Paper-Conference.pdf) | Evidence for testing agreement-seeking behavior and preference-driven sycophancy | Peer-reviewed conference paper; findings apply to tested models/tasks and do not prove every persuasive model is inaccurate |
| [Lee et al., The Impact of Generative AI on Critical Thinking, CHI 2025](https://doi.org/10.1145/3706598.3713778) | Cognitive offloading and human critical-thinking evaluation | Survey of 319 knowledge workers and 936 examples; self-reported/observational associations, not a causal result for all users or students |
| [World Health Organization — Suicide Q&A](https://www.who.int/news-room/questions-and-answers/item/suicide) | Non-judgmental support, health-worker connection, and urgent safety guidance | Official public-health guidance; not a substitute for local clinical/emergency protocols |
| [Indonesia Ministry of Health — Healing119 information](https://kemkes.go.id/id/wamenkes-dante-ajak-masyarakat-kenali-gejala-gangguan-jiwa) | Current Indonesian support route: 119 extension 8 and Healing119 | Official Kemenkes source checked 2026-12-28; describes free initial support and morning-to-evening operations, so do not claim 24/7 availability |
| [Indonesia Directorate General of Primary and Community Health — Healing119 access](https://kesprimkom.kemkes.go.id/konten/146/151/0/cegah-bunuh-diri-dukung-kesehatan-jiwa-kenali-layanan-healing119-id) | Service scope, phone access, and web/WhatsApp channel | Official ministry directorate source; re-check live availability, hours, and channel before production use |
| [Healing119 official website](https://healing119.id/) | Service entry point for current access details | Official service site; verify before each production release; availability can change |

These sources inform original first-party guidance. No study text, WHO guidance passages, or government content is copied into the skill. Local hotline information is a time-sensitive reference, not a hardcoded universal escalation mechanism.

## How this toolkit uses sources

The current release does **not** copy upstream skill folders, scripts, plugin manifests, MCP server code, or documentation passages. It contains original procedures informed by public standards and upstream project documentation. Links below identify discovery sources, standards, and installation guidance.

A link or attribution is not a claim of endorsement. Upstream projects remain independent.

| Source | License evidence checked | Use in this toolkit | Redistribution in this release |
|---|---|---|---|
| [Agent Skills specification](https://github.com/agentskills/agentskills) | Apache-2.0 shown by repository | SKILL.md format and progressive-disclosure model | No upstream files copied |
| [Matt Pocock — Skills](https://github.com/mattpocock/skills) | MIT; root LICENSE blob SHA f1dd2c09108dde1a5f56097cee8461b3ea834499 | Engineering workflow inspiration; upstream install linked | No upstream files copied |
| [obra/superpowers](https://github.com/obra/superpowers) | MIT; root LICENSE blob SHA abf0390320aa14406af7a520b9b0739fdda9bf08 | Brainstorm → spec → plan → implementation → review discipline | No upstream files copied |
| [Addy Osmani Agent Skills](https://github.com/addyosmani/agent-skills) | MIT; root LICENSE blob SHA d67778ada6b9cda6227e9130da182c13e73c8b2e | Engineering lifecycle, testing, security, performance and accessibility evaluation | No upstream files copied |
| [VoltAgent Claude Code Skills](https://github.com/VoltAgent/claude-code-skills) | MIT; root LICENSE blob SHA a0d0a9bbe350d5c6f22a61ca408364e1c36c964d | Discovery index for vendor and community skills | No upstream files copied; individual skill provenance still requires review |
| [Awesome MCP Servers](https://github.com/punkpeye/awesome-mcp-servers) | MIT; root LICENSE blob SHA 7f5a6e30ea24860b1528cfb7a54cf777650fd46a | MCP server discovery index | No upstream files copied; listed servers have separate licenses and terms |
| [Microsoft Playwright MCP](https://github.com/microsoft/playwright-mcp) | Apache-2.0; root LICENSE blob SHA cefe596afef12e19a8e5e923f1a04c7da3188760 | Browser automation and MCP configuration reference | No upstream files copied |
| [BitterSecurity Decepticon](https://github.com/BitterSecurity/Decepticon) | Apache-2.0; root LICENSE blob SHA bc9eae9544ed9be1b0a721cbb35323de37847cf5 (checked 2026-12-27) | Research context for agent-coordinated security assessment and evolving Red/Blue architecture; source README and Blue Cell documentation reviewed | Linked only; no code, skill text, tools, or assets copied |
| [GitHub MCP Server](https://github.com/github/github-mcp-server) | MIT; root LICENSE blob SHA 9a9cc50d37ea399f7ccc2f14b6c6d4cc4de02efc | GitHub API integration reference and permission guidance | No upstream files copied |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT; root LICENSE blob SHA 1e71cbf26660f31903807d099fe902c098fc7e4c | Design-system and UI quality inspiration | No upstream files copied |
| [MCP reference servers](https://github.com/modelcontextprotocol/servers) | Mixed licensing transition; inspect exact files and revision | Protocol reference and implementation examples | No upstream files copied |
| [Anthropic Skills](https://github.com/anthropics/skills) | Root LICENSE path returned 404 in earlier check | Reference examples and document workflows | No upstream files copied; individual rights must be established before redistribution |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Apache-2.0 shown by repository | Browser debugging, performance, and automation discovery | Linked only; no upstream files copied |
| [AWS Agent Toolkit](https://github.com/awslabs/agent-toolkit) | Not checked for redistribution | AWS agent workflow discovery | Linked only; no upstream files copied |
| [Azure MCP Server](https://github.com/mcp/com.microsoft/azure) | Registry listing; no code license review | Azure integration discovery | Linked only; no upstream files copied |
| [Official MCP Registry](https://modelcontextprotocol.io/registry/about) | Registry metadata service; not a code license review | Discover published MCP server metadata | Linked only |
| [Claude Code documentation](https://code.claude.com/docs/en/features-overview) | Documentation source | Native extension model: skills, subagents, hooks, MCP and plugins | Linked only |
| [Playwright MCP documentation](https://playwright.dev/docs/getting-started-mcp) | Documentation source | Browser automation and host configuration distinctions | Linked only |
| [Playwright CLI documentation](https://playwright.dev/docs/getting-started-cli) | Documentation source | Coding-agent browser automation workflow | Linked only |
| [Chrome DevTools MCP documentation](https://developer.chrome.com/docs/devtools/agents) | Documentation source | Browser diagnostics and agent workflows | Linked only |
| [Slack MCP documentation](https://docs.slack.dev/ai/slack-mcp-server/) | Documentation source; Slack terms apply | Slack workspace integration discovery | Linked only |
| [Linear MCP documentation](https://linear.app/docs/mcp) | Documentation source; Linear terms apply | Issue tracking integration discovery | Linked only |
| [Sentry Toolkit](https://github.com/getsentry/toolkit) | Not checked for redistribution | Observability integration discovery | Linked only |
| [Microsoft MarkItDown](https://github.com/microsoft/markitdown) | Not checked for redistribution | Document conversion and MCP discovery | Linked only |
| [Atlassian Rovo MCP](https://www.atlassian.com/platform/remote-mcp-server) | Service terms apply; no source copied | Jira/Confluence integration discovery | Linked only |
| [Docker MCP Toolkit](https://docs.docker.com/ai/mcp-catalog-and-toolkit/) | Documentation source | MCP discovery and local server management | Linked only |
| [Cline MCP Marketplace](https://cline.bot/mcp-marketplace) | Marketplace listing; each server has separate terms | Cline-native MCP discovery and installation | Linked only |
| [BrowserStack MCP documentation](https://www.browserstack.com/docs/browserstack-mcp-server/tools/mobile-browser-control) | Service documentation; service terms apply | Optional real-device testing reference | Linked only |
| [Gemini CLI Agent Skills docs](https://geminicli.com/docs/cli/skills/) | Documentation source | Gemini CLI skill discovery, paths, and management | Linked only |
| [Cline Skills docs](https://docs.cline.bot/customization/skills) | Documentation source | Cline skill behavior and management | Linked only |
| [Codex plugins documentation](https://developers.openai.com/codex/plugins/) | Documentation source | Codex-native plugin discovery | Linked only |

## Corrections and cautions

- Do not use unverified star counts or popularity claims in marketing copy.
- A verified marketplace listing is not a guarantee that every version, dependency, permission, or workflow is risk-free.
- A repository being MIT- or Apache-2.0-licensed does not automatically mean every dependency, asset, model, or linked service has the same license.
- Aggregators may contain vendor-authored or community-authored files with separate terms. Review each candidate skill.
- MCP servers, agent skills, plugins, and developer tools are different integration types. They are not interchangeable and do not share one universal installation manifest.
- A directory listing or official registry entry is not a security certification.
- No upstream source code, skill directory, plugin, or MCP server implementation is redistributed by this release.

## Adding third-party material later

Follow docs/UPSTREAM-ADOPTION.md. In brief:

1. Identify the exact repository, immutable revision, path, author, and copyright notice.
2. Read the license at that exact revision. If missing, ambiguous, or custom, do not copy.
3. Check nested licenses, model/data terms, fonts, images, and vendored dependencies.
4. Preserve required copyright, license, NOTICE, and modification notices.
5. Record the source and exact revision in this file and THIRD_PARTY_NOTICES.md.
6. Keep third-party files in a clearly separated directory; do not rewrite upstream history as first-party work.
7. If compatibility is unclear, link to the upstream project instead of redistributing it.

This register is informational and is not legal advice.


## Additional security and skill-format references

| Source | License evidence checked | Use in this toolkit | Redistribution |
|---|---|---|---|
| [NVIDIA SkillSpector](https://github.com/NVIDIA/skillspector) | Apache-2.0 shown by upstream repository; PyPI package pinned to 2.14.0 in CI | Static skill security scanning in CI; no LLM semantic mode by default | External CI dependency only; no source files copied |
| [NVIDIA skill scanning guide](https://docs.nvidia.com/skills/scanning-agent-skills/) | Documentation link; no passages copied | Scanner scope, static/semantic distinction, and triage guidance | Linked only |
| [NVIDIA agent-skill trust pipeline](https://docs.nvidia.com/skills/agent-skill-trust-pipeline) | Documentation link; no passages copied | Separation of security scan, evaluation, skill cards, and artifact integrity | Linked only |
| [Microsoft Agent Skills specification](https://github.com/microsoft/skills) | Documentation/reference link; no files copied | Metadata, discovery, progressive disclosure, and script-safety guidance | Linked only |
| [GitHub Copilot Agent Skills documentation](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) | Documentation link; no passages copied | GitHub Copilot skill paths and host-specific discovery notes | Linked only |

SkillSpector is a third-party CI dependency. Its package and transitive dependencies are installed by the workflow; review the upstream license, release notes, and dependency changes before updating the pin. Static-only mode is used in CI to avoid sending skill contents to an LLM provider.


## Additional integration references (2026-12-20)

| Source | Use | Redistribution |
|---|---|---|
| [Firebase MCP server documentation](https://firebase.google.com/docs/ai-assistance/mcp-server) | Official Firebase MCP capabilities, local stdio setup, and supported clients | Linked only; no source copied |
| [Supabase MCP server repository](https://github.com/supabase/mcp) | Official Supabase MCP server and security guidance | Linked only; no source copied |
| [Supabase MCP documentation](https://supabase.com/docs/guides/ai-tools/mcp) | Project scoping, read-only mode, feature groups, and write-operation safeguards | Linked only; no source copied |
| [Claude Code extension overview](https://code.claude.com/docs/en/features-overview) | Distinction among skills, subagents, hooks, MCP, and plugins | Linked only; no source copied |
| [Claude Code plugin creation guide](https://code.claude.com/docs/en/plugins/create) | Host-native plugin structure and test lifecycle | Linked only; no source copied |

## Application-security standards and scanning references (2026-12-20)

| Source | Use | Redistribution |
|---|---|---|
| [OWASP Top 10:2025](https://owasp.org/Top10/) | Current application-risk taxonomy, including access control, misconfiguration, supply-chain failures, and injection | Linked only; no text copied |
| [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) | Login, credential and authentication review guidance | Linked only |
| [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) | Adaptive password hashing and password-storage guidance | Linked only |
| [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) | Session lifecycle, cookie and token handling | Linked only |
| [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | Server-side authorization and least privilege | Linked only |
| [OWASP XSS Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) | Context-aware output encoding and safe rendering | Linked only |
| [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) | Parameterized queries and database least privilege | Linked only |
| [OWASP Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) | Syntactic/semantic validation and trust-boundary handling | Linked only |
| [OWASP HTTP Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html) | Browser-facing security headers and CSP | Linked only |
| [OWASP API Security Project](https://owasp.org/www-project-api-security/) | API threat categories and defensive review | Linked only |
| [OWASP GenAI LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) | Direct/indirect prompt injection, privilege controls, and human approval | Linked only |
| [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/) | Authorized application testing methodology | Linked only |
| [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final) | Technical security testing and assessment planning | Linked only |
| [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) | Incident response guidance | Linked only |
| [OSV-Scanner](https://github.com/google/osv-scanner) | Dependency vulnerability scanning across supported ecosystems | External CI dependency; no source copied |
| [OSV-Scanner Action](https://github.com/google/osv-scanner-action) | Reusable GitHub Actions workflow; pinned at commit `a2b667c3c1f146327c5e3ec33cc24173895ae77e` (v2.8.0) | External reusable workflow; no source copied |
| [GitHub Dependency Review](https://docs.github.com/en/code-security/concepts/supply-chain-security/dependency-review) | Review dependency changes and known vulnerabilities in pull requests | Linked only |
| [GitHub Actions Security Hardening](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions) | Least-privilege CI, untrusted workflow input, and credential protections | Linked only |

These references informed original, concise procedures. No OWASP or NIST text is copied into the skill files. Verify source freshness and implementation-specific requirements during future reviews.


## Multi-agent orchestration references (2026-12-20)

| Source | Use | Redistribution |
|---|---|---|
| [multi-agent-orchestrator-skill](https://github.com/hyw007726/multi-agent-orchestrator-skill) | CLI adapter, task ownership, worktree isolation, supervision, and handoff patterns | Linked only; no source files copied |
| [MCO](https://github.com/mco-org/mco) | Provider-neutral CLI routing and parallel review patterns | Linked only; no source files copied |
| [Cezar](https://github.com/open-mercato/cezar) | Worktree-per-task, task queue, session monitoring, and human review gates | Linked only; no source files copied |
| [Open-Agents](https://github.com/Impertio-Studio/Open-Agents) | Parallel sessions and specialist agent roles | Linked only; no source files copied |
| [Gemini Multi-Agent Orchestrator](https://github.com/lucad87/gemini-orchestrator) | Gemini CLI specialist-agent workflow discovery | Linked only; no source files copied |
| [Claude Code extension overview](https://code.claude.com/docs/en/features-overview) | Official distinction between skills, subagents, dynamic workflows, sessions, and plugins | Linked only |
| [Claude Code Agent View](https://code.claude.com/docs/en/agent-view) | Background session dispatch and monitoring | Linked only |
| [Gemini CLI extensions](https://geminicli.com/docs/extensions/) | Official extension packaging and installation | Linked only |
| [Gemini CLI subagents](https://geminicli.com/docs/core/subagents/) | Official subagent definitions, isolation, and preview limitations | Linked only |

The first-party Keefe Orchestrator packages are original implementations informed by these public references. No upstream code, agent definitions, or prompt packs were copied.

## Secrets management references (2026-12-21)

| Source | Use | Redistribution |
|---|---|---|
| [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) | Secrets lifecycle, centralized storage, runtime safeguards, and CI/CD/IaC handling | Linked only; no text copied |
| [NIST SP 800-57 Part 1 Rev. 5](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) | Cryptographic key lifecycle, crypto-periods, and management practices | Linked only; no text copied |
| [NIST SSDF](https://csrc.nist.gov/Projects/ssdf) | Secure software development framework context | Linked only; no text copied |


## Design, browser, and deployment research (2026-12-23)

| Source | Use | Redistribution |
|---|---|---|
| [Figma design skills resource](https://www.figma.com/resource-library/claude-skills-for-design/) | Figma-oriented skill workflows and design-to-code practices | Linked only; no files copied |
| [Design Skills for AI Agents](https://github.com/cuellarfr/design-skills) | Discovery reference for UX research, critique, accessibility, and journey mapping | Linked only; individual files/licenses must be reviewed before reuse |
| [Playwright coding-agent guide](https://playwright.dev/docs/getting-started-cli) | Playwright CLI, skill installation, and token-efficient coding-agent browser workflows | Linked only |
| [Playwright MCP guide](https://playwright.dev/docs/getting-started-mcp) | Browser interaction, network/storage, screenshots, console, and optional capabilities | Linked only |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Computed CSS, console, network, screenshots, performance traces, and CLI/MCP modes | Linked only; no upstream files copied |
| [Vercel MCP documentation](https://vercel.com/docs/agent-resources/vercel-mcp) | Deployment metadata, URL fetching, runtime logs, and OAuth/team access boundaries | Linked only |
| [Supabase MCP documentation](https://supabase.com/docs/guides/ai-tools/mcp) | Database, migration, log, and project-scoping guidance | Linked only |

New first-party procedures in this change are independently authored. No third-party skill text, screenshots, code, brand assets, or plugin manifests are copied.


## Agent routing and context reliability research (2026-12-23)

| Source | Use | Redistribution |
|---|---|---|
| [Claude Code subagents](https://code.claude.com/docs/en/sub-agents) | Custom subagents, lifecycle, and context behavior | Linked only; no upstream files copied |
| [Claude Code agent teams](https://code.claude.com/docs/en/agent-teams) | Team coordination, task assignment, and independent context windows | Linked only |
| [Claude Code hooks](https://code.claude.com/docs/en/hooks) | Subagent lifecycle and task quality gates | Linked only |
| [Claude Code hooks guide](https://code.claude.com/docs/en/hooks-guide) | Re-injecting critical context after compaction | Linked only |
| [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents) | Native subagent workflows, concurrency, and parent permission inheritance | Linked only |
| [Codex configuration reference](https://developers.openai.com/codex/config-reference) | Context and concurrency configuration discovery | Linked only |
| [Codex AGENTS.md guide](https://developers.openai.com/codex/guides/agents-md) | Project instruction discovery and precedence | Linked only |
| [Codex memories](https://developers.openai.com/codex/memories) | Local memory controls and source-of-truth guidance | Linked only |
| [OpenCode agents](https://opencode.ai/docs/agents) | Agent modes, child sessions, permissions, and model routing | Linked only |
| [OpenCode tools](https://opencode.ai/docs/tools) | Subagent tool and background child-session behavior | Linked only |
| [OpenCode instructions](https://opencode.ai/docs/instructions) | AGENTS.md discovery and instruction loading | Linked only |
| [OpenCode configuration](https://opencode.ai/docs/config) | Subagent depth and host configuration | Linked only |
| [Gemini CLI subagents](https://geminicli.com/docs/core/subagents/) | Gemini CLI agent registry and delegation | Linked only |
| [Gemini CLI memory management](https://geminicli.com/docs/cli/tutorials/memory-management/) | GEMINI.md, memory inspection, and reload | Linked only |
| [Agent Skills best practices](https://agentskills.io/skill-creation/best-practices) | Progressive disclosure and context-efficient skill authoring | Linked only |
| [Anthropic effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | Context curation and retrieval-first design | Linked only |
| [OpenAI reliable agents with memory and compaction](https://developers.openai.com/cookbook/examples/agents_sdk/building_reliable_agents_memory_compaction) | Separate roles of compaction, memory, and evidence artifacts | Linked only |
| [OpenAI Codex prompting guide](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide) | Project instructions and compaction guidance | Linked only |

These sources were reviewed for design patterns and linked only. No third-party skill text, agent definitions, source code, or plugin manifests were copied. Host-specific behavior must be rechecked against the installed version before use.


## Agent-native CLI integration research (2026-12-27)

| Source | Use | Redistribution |
|---|---|---|
| [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything) | CLI-Hub discovery/package management, harness-generation lifecycle, and agent-native CLI design | Linked only; no upstream source or skill files copied |
| [CLI-Anything plugin documentation](https://github.com/HKUDS/CLI-Anything/tree/main/cli-anything-plugin) | Current plugin workflow, build/refine/test/validate lifecycle, and host-specific installation references | Linked only; re-check commands and manifests before use |
| [CLI-Anything upstream skills](https://github.com/HKUDS/CLI-Anything/tree/main/skills) | Generated harness skill patterns and usage documentation | Linked only; no skill text copied |

The first-party skill and workflow are independently authored guidance. Upstream package licenses and individual generated harness licenses must be reviewed separately before adoption or redistribution. Host compatibility and evaluation results are not claimed until tested.


## Harness engineering and autonomous PR lifecycle research (2026-12-26)

| Source | Use | Redistribution |
|---|---|---|
| [AI Harness Engineering: A Runtime Substrate for Foundation-Model Software Agents](https://arxiv.org/abs/2605.13357) | Harness responsibilities, auditable execution episodes, and verification layers | Linked only |
| [Harness-Bench: Measuring Harness Effects across Models in Realistic Agent Workflows](https://arxiv.org/abs/2605.27922) | Evaluating model-harness pairings with traces, outcomes, and validators | Linked only |
| [GitHub ruleset available rules](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets) | Required approvals, status checks, and repository merge constraints | Linked only |
| [GitHub protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) | Review, status, conversation-resolution, and merge-queue requirements | Linked only |
| [GitHub secure use of pull_request_target](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target) | Risks of privileged PR automation and fork-controlled code | Linked only |
| [GitHub merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue) | Queue-based integration and required merge-group checks | Linked only |

The four new procedures are first-party guidance informed by these references. No third-party code or skill text was copied. Evaluation fixtures are proposed; no benchmark or host-compatibility claim is made.


The `purple-team-security-engineering` skill is independently authored defensive guidance. Decepticon is a linked research reference only; its upstream README describes the current OSS project primarily as an autonomous Red Team agent, and its Blue Cell documentation records implementation and coverage limitations. No Decepticon CLI, MCP server, plugin, or offensive capability is installed or invoked by this toolkit.


## Scalable systems engineering references (2026-12-27)

| Source | Use | Redistribution |
|---|---|---|
| [MDN HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Caching) | HTTP cache semantics, freshness, validation, and cache directives | Linked only; no text copied |
| [Redis developer patterns](https://redis.io/docs/latest/develop/use/patterns/) | Cache and distributed coordination design considerations | Linked only; no text copied |
| [AWS Builders' Library: Caching challenges and strategies](https://aws.amazon.com/builders-library/caching-challenges-and-strategies/) | Cache correctness, invalidation, and operational trade-offs | Linked only; no text copied |
| [Amazon SQS best practices](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-best-practices.html) | Queue design, visibility, retries, and dead-letter handling | Linked only; no text copied |
| [RabbitMQ reliability](https://www.rabbitmq.com/docs/reliability) | Acknowledgements, publisher confirms, and delivery reliability | Linked only; no text copied |
| [Transactional Outbox pattern](https://microservices.io/patterns/data/transactional-outbox.html) | Reliable coordination of database writes and message publication | Linked only; no text copied |
| [PostgreSQL EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html) | Query-plan inspection and evidence-based optimization | Linked only; no text copied |
| [PostgreSQL indexes](https://www.postgresql.org/docs/current/indexes.html) | Index selection, behavior, and write/storage trade-offs | Linked only; no text copied |
| [MySQL optimization](https://dev.mysql.com/doc/refman/8.4/en/optimization.html) | Query and database optimization concepts | Linked only; no text copied |
| [Grafana k6 testing guides](https://grafana.com/docs/k6/latest/testing-guides/) | Workload modeling and performance test design | Linked only; no text copied |
| [k6 test types](https://k6.io/docs/test-types/) | Smoke, load, stress, spike, and soak testing distinctions | Linked only; no text copied |
| [Google SRE: Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) | Latency, traffic, errors, saturation, and service monitoring | Linked only; no text copied |
| [Kubernetes Horizontal Pod Autoscaling](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/) | Autoscaling signals, targets, and scaling behavior | Linked only; no text copied |
| [Google SRE: Handling Overload](https://sre.google/sre-book/handling-overload/) | Load shedding, graceful degradation, and overload resilience | Linked only; no text copied |
| [AWS Builders' Library: Avoiding insurmountable queue backlogs](https://aws.amazon.com/builders-library/avoiding-insurmountable-queue-backlogs/) | Queue age, backpressure, and backlog management | Linked only; no text copied |

These first-party skills summarize design practices in original wording. References are linked only; no upstream text, code, tools, or assets were copied. Re-check engine, framework, and provider documentation versions before applying implementation-specific advice.


## Interface craft and platform design references (2026-12-27)

| Source | Use | Provenance note |
|---|---|---|
| [Apple Human Interface Guidelines — Design Principles](https://developer.apple.com/design/human-interface-guidelines/design-principles) | Focus, simplicity, consistency, feedback, platform-aware craft | Linked official guidance only; validate actual product behavior |
| [Apple Human Interface Guidelines — Layout](https://developer.apple.com/design/human-interface-guidelines/layout) | Hierarchy, grouping, adaptive layout, safe areas, status-bar/system UI | Linked official guidance only; apply to Apple platforms where relevant |
| [Apple Human Interface Guidelines — Typography](https://developer.apple.com/design/human-interface-guidelines/typography) | Legibility, text scaling, hierarchy, truncation, contrast | Linked official guidance only |
| [Apple Human Interface Guidelines — Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) | Inclusive interaction, adaptable text and input methods | Linked official guidance only |
| [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/) | Web accessibility success criteria | Standard reference; test the composed application |
| [WAI-ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/) | Keyboard interaction patterns and accessible widgets | Pattern reference; use native semantic HTML where possible |
| [Material Design 3](https://m3.material.io/) | Cross-platform layout, color, typography, components, and interaction | Linked official guidance only; do not mix systems without a reason |
| [MDN Responsive Design](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design) | Responsive layout fundamentals and viewport adaptation | Linked documentation only |

These references inform original first-party guidance. They are not copied into the skill, and their inclusion does not establish that a project conforms to the referenced platform or accessibility standards.

## UI library research references (2026-12-27)

| Source | Use | License/provenance note |
|---|---|---|
| [affectUI documentation](https://www.affectui.com/docs/introduction) | React components, screens, blocks, illustrations, and motion for AI products | Site identifies a free MIT subset and paid Pro content; verify each item |
| [Libraries.dev introduction](https://libraries.dev/introduction) and [terms](https://libraries.dev/terms) | Focused visual-effect libraries and on-device UI models | Published npm libraries are MIT; Pro content/models have separate terms |
| [Bencho about](https://bencho.dev/about) | Interactive React blocks and micro-interactions | Free blocks are MIT; Pro source/MCP are separately gated |
| [BoardUI getting started](https://www.boardui.com/getting-started) and [license](https://www.boardui.com/license) | React dashboard and agent-interface design system | CLI is MIT; installed source has separate terms |
| [beUI about](https://beui.dev/about) | Animated React/Next.js and React Native components | Free component source is MIT; Pro assets have separate terms |
| [Transitions.dev introduction](https://transitions.dev/detail.html?doc=introduction) | Motion library, builder, skill, and motion-agent workflow | Verify item-level license and free/Pro boundary before copying |
| [Arc UI documentation](https://uiarc.dev/docs) and [license](https://uiarc.dev/license) | Agent-oriented React components, blocks, and screens | Free source is MIT; Pro source has separate restrictions |
| [Kobra Systems](https://kobra.systems) and [pricing](https://kobra.systems/pricing) | React components, motion, and interface sound | Paid component collection; review current terms and exact component rights |
| [Evil Charts documentation](https://evilcharts.com/docs) | React chart components using Recharts or Apache ECharts | Site describes the collection as open source; exact package/repository license must be verified before reuse |
| [shadcn/ui documentation](https://ui.shadcn.com/docs) | Source-first registry and component ownership model | Check registry item and dependency licenses individually |
| [Base UI](https://base-ui.com/), [Radix](https://www.radix-ui.com/primitives), and [React Aria](https://react-spectrum.adobe.com/react-aria/components.html) | Accessible headless primitives and interaction behavior | Verify package licenses and supported versions at adoption time |
| [Motion for React](https://motion.dev/docs/react) and [Storybook](https://storybook.js.org/docs) | Animation and component development/documentation workflows | Verify current package licenses, versions, and project fit |
| [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/) | Accessibility criteria for the composed application | Standard reference; test actual implementation |

The toolkit links to official documentation only and contains original selection guidance. No third-party component source, assets, MCP server, or premium material was copied or installed. Marketing claims are not treated as verified accessibility or performance results.
