---
name: free-llm-api-provider-setup
description: Discover, verify, select, and safely configure free-tier LLM API providers for coding agents, including protocol compatibility, quotas, privacy, routing, and rollback.
---

# Free LLM API provider setup

## Objective

Help a user evaluate a free-tier LLM API and connect it to the coding agent they actually use. Treat provider lists and setup skills as discovery aids, not proof that an API is free, safe, available, compatible, or suitable for confidential work.

## Trigger examples

Use this skill when the user asks to:
- find or compare free LLM API providers or API keys;
- configure a free-tier API for Claude Code, Codex, OpenCode, Cline, or another coding agent;
- combine provider catalogs, an existing API key, and a local model gateway;
- diagnose provider quotas, model compatibility, protocol translation, or fallback routing.

Do not use it for local-only inference with Ollama or LM Studio when no hosted API is involved; use `model-routing` or the relevant local-runtime guidance. For a general API design review unrelated to free-tier setup, use `api-integration-review`.

## Procedure

### 1. Establish the current setup without changing it

Record:
- the coding agent and host version;
- the current provider, base URL, model ID, and API protocol, with secrets redacted;
- whether an existing configuration already works;
- the user's actual goal: coding quality, tool calling, low latency, multimodal input, or resilient access.

Read existing configuration before proposing edits. Back up the relevant agent settings and preserve plugins, MCP servers, hooks, model aliases, permissions, and environment variables. Do not replace an existing provider list or configuration file wholesale when a targeted change is possible.

### 2. Discover candidates from more than one source

Use the source guide in [references/provider-catalogs.md](references/provider-catalogs.md). The two catalogs have different maintenance and verification approaches. Treat their contents as leads:
- distinguish first-party model-provider APIs from third-party inference platforms and aggregators;
- check the catalog's last-updated date and the exact provider/model entry;
- note whether a row is live-probed, unverified, degraded, or based only on a published catalog;
- inspect the exact upstream skill or documentation file before adapting its instructions.

Do not copy third-party hooks, scripts, plugins, binaries, or broad agent instructions just to use a provider list. Do not install a provider, skill, gateway, or package without the user's approval.

### 3. Verify each provider from primary sources

For every serious candidate, inspect the provider's own current API, pricing, privacy, terms, status, and model documentation. Record the checked date and the exact model ID. Confirm:
- whether the free allowance is permanent, a trial, a temporary promotion, or metered credit;
- request/token quotas, concurrency, reset window and timezone, output caps, and rate-limit behavior;
- whether a card, phone, government-ID or other identity verification is required;
- eligible countries/regions, minimum account age, acceptable-use restrictions, and commercial-use limits;
- prompt/output logging, human review, training use, retention, deletion, and data residency;
- tool/function calling, streaming, reasoning, vision, context limits, and model retirement dates.

Never infer “no credit card” from “free”, or “permanent” from a currently zero-priced model. A free allowance may stop at its limit, change without notice, or share quota across models. Do not recommend bypassing age, region, identity, rate-limit, or provider eligibility rules. If official evidence is missing or inconsistent, mark the claim unverified and do not present it as a fact.

### 4. Select the smallest useful provider set

Compare candidates on coding reliability, tool-call support, latency, context, output limits, quota, privacy, account eligibility, and recovery behavior. Prefer one well-documented primary provider and at most one independently operated fallback for an initial setup. Avoid routing sensitive or private repository content to a provider whose data handling is unknown.

Use `model-routing` for capability and task-fit decisions and `api-integration-review` for deeper data-flow, authentication, and contract review. A successful health probe does not establish coding quality or reliable tool calling.

### 5. Match the API protocol to the coding agent

Identify the exact wire protocol supported by both sides. Do not assume that every OpenAI-compatible API can directly serve every coding agent.

In particular:
- Claude Code expects the Anthropic Messages protocol.
- An endpoint that only implements OpenAI Chat Completions is not made Anthropic-compatible by changing its base URL.
- For an OpenAI-compatible upstream, use a maintained, reviewed protocol bridge that explicitly supports the required Claude Code features, or use a coding client that natively supports that upstream protocol.
- Test multi-turn tool calls, streaming, system prompts, token accounting, errors, and model naming; protocol translation can be incomplete even when a simple chat test succeeds.

A local gateway such as OpenLapwing is one example documented for Anthropic Messages ↔ OpenAI Chat/Gemini translation. It is not a security certification or an automatic recommendation. Review its current source, release provenance/checksum, telemetry defaults, local bind address, credential storage, update path, and restore behavior before installing it. Prefer a release checksum or reproducible build over piping an installer directly into a shell. Keep gateways bound to loopback unless a reviewed deployment design explicitly requires otherwise.

### 6. Protect keys and provider-bound data

- Keep provider credentials only in an operating-system secret store or an approved secrets manager. Credential values must not appear in prompts, transcripts, repository files, issue reports, or logs.
- Use the operating system's secret store, an approved secrets manager, or the provider/gateway's documented local credential store. Environment variables are acceptable for local development when their exposure and persistence are understood.
- Use a narrowly scoped key; support rotation and revocation.
- Do not place credentials in shell command arguments or URLs where history, process listings, or logs may capture them.
- Explain that prompts, source excerpts, and tool outputs sent through a hosted API leave the local machine and are handled under that provider's terms.
- Use synthetic, non-sensitive test input until the provider's data-handling terms have been checked.

If the user already has a FreeLLM Vault or equivalent account integration, inspect its official import flow and permissions. Import only selected providers and keys; do not enable automatic synchronization or grant broad access by default.

### 7. Configure incrementally and verify

Make one provider/configuration change at a time. Before writing persistent agent or provider configuration, show the exact files and changes and obtain the user's confirmation for those specific edits. Never silently apply persistent changes. Keep a copy of the original configuration and use the host's documented restore path. Test with a harmless synthetic prompt and verify:
1. authentication and the exact model ID;
2. streaming and expected response format;
3. coding-agent tool/function calls across more than one turn;
4. context/output limits and rate-limit errors;
5. provider data/privacy settings and telemetry configuration;
6. fallback behavior, if configured, without silently changing to an unsuitable model.

Do not claim a provider is working based on a model catalog listing alone. Record the exact test, date, response status, and limitations. Never use paid models or metered endpoints as an unannounced fallback from a free route.

### 8. Provide rollback and a reviewable result

Return a concise setup record containing provider and model, source URLs, free-tier eligibility/limits, protocol, data-handling caveats, configuration changes, test evidence, unresolved questions, and rollback instructions. Confirm the original configuration remains recoverable. Revoke a key if it was exposed; do not merely delete the message or configuration line.

## Required output

For each recommended route, provide:
- provider classification and exact model ID;
- official pricing/terms/privacy/API sources and checked date;
- free-tier constraints and account eligibility;
- agent protocol compatibility and whether a bridge is required;
- credential-storage approach and data transmitted;
- test evidence, failure/fallback behavior, and rollback steps;
- explicit `Verified`, `Inferred`, or `Unverified` labels where evidence differs.

## Stop conditions

Stop before account creation, accepting terms, adding a payment method, enabling billable resources, importing credentials, changing persistent agent settings, enabling cloud sync, or installing a gateway unless the user has explicitly authorized that specific action. Never bypass provider eligibility or billing controls.

## Related toolkit skills

- `model-routing` — choose a model for the task.
- `api-integration-review` — review the API contract and data flow.
- `connector-integration-engineering` — compare connectors, APIs, MCP, and CLI options.
- `agent-skill-security-review` — inspect third-party skills, hooks, and supporting files before adoption.
