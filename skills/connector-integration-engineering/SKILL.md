---
name: connector-integration-engineering
description: Evaluate and integrate external services through APIs, native connectors, OAuth, webhooks, and least-privilege data access.
---
# Connector Integration Engineering

## Procedure
1. Define the user task and the exact data/actions required.
2. Compare native connector, official SDK/API, MCP server, CLI, and manual export.
3. Verify publisher, canonical source, maintenance, license, terms, data residency, retention, and pricing.
4. Map authentication scopes and data flows; begin read-only.
5. Define input/output schemas, pagination, rate limits, retries, idempotency, and error handling.
6. Protect tokens in a host secret store; never place credentials in prompts, logs, or committed configuration.
7. Use sandbox/test accounts and synthetic data for initial validation.
8. Add contract tests, audit logs, timeouts, and disconnect/revocation procedures.
9. Document supported operations, unavailable capabilities, and known limitations.

## Output
Decision record, data-flow diagram, permission matrix, setup steps, test evidence, and revocation plan.

## Guardrails
Do not connect services or authorize account access without user consent. Never assume an integration is free, installed, compatible, or read-only based on its name.
