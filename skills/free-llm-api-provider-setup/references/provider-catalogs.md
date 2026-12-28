# Free LLM API provider catalogs and gateway references

Checked: **2026-12-28**. Catalog content, free tiers, account eligibility, and endpoint behavior can change after this date. Re-check each provider's official documentation before use.

## Discovery catalogs

### Manifest — awesome-free-llm-apis

- Repository: https://github.com/mnfst/awesome-free-llm-apis
- Skill: https://github.com/mnfst/awesome-free-llm-apis/blob/6e244868c39cc2b2bad6006959caa4f32472a2fc/free-llm-apis/SKILL.md
- License checked: CC0-1.0 at root license blob `0e259d42c996742e9e3cba14c677129b2c1b6311`.
- The catalog separates APIs operated by model providers from third-party inference platforms. Its skill contains setup references and examples for OpenAI-compatible APIs.
- Freshness caveat: the README reported catalog data updated on 2026-12-28, while the generated reference files inspected in this revision said their underlying data was last updated 2026-11-15. Treat the generated provider details as potentially stale; verify current official docs.
- This toolkit authors its own procedure. The upstream skill, scripts, hooks, and repository files are not copied or installed.

### Open Free LLM API — awesome-freellm-apis

- Repository: https://github.com/open-free-llm-api/awesome-freellm-apis
- README revision checked: `6d9795280d89c516e9a3f9792221b369209a6ced`.
- License checked: MIT at root LICENSE blob `eac465657bf303c7359081715cec9a695c62f554`.
- The README describes a provider directory, model catalog, and dated health report; its Claude Code example correctly warns that OpenAI Chat Completions is not the Anthropic Messages protocol.
- Its 2026-12-28 STATUS.md snapshot reported 4 providers operational, 10 degraded/partial, and 7 unverified out of 21 tracked providers. These are maintainer-reported probe results, not an independent security audit or a guarantee for a particular account, region, model, or request.
- The repository is a directory and status reference, not an independent certification of every listed provider.

## Example local protocol gateway

### OpenLapwing

- Repository: https://github.com/open-free-llm-api/openlapwing
- README revision checked: `35c2f1fca983516adea873de478166f91f89bdcc`.
- License checked: MIT at root LICENSE blob `d0d3d47aacef40519494226740a723590b3b17b4`.
- Its documentation describes a local gateway at `127.0.0.1:8399`, protocol translation, provider routing, and Claude Code integration.
- Its Windows/desktop and CLI release artifacts, checksums, telemetry settings, credential store, network binding, and agent-configuration takeover/restore behavior must be reviewed at the exact release being considered.
- This is a relatively new project; the inspected documentation and source are not evidence of an independent security audit. Review the source and release before installing.

## Verification sources by provider

Use each provider's own official sources rather than relying on the catalog's summary:

| Question | Preferred source |
|---|---|
| Free allowance, credits, payment and quotas | Official pricing, billing and rate-limit documentation |
| Model IDs, modalities, protocol and deprecation | Official API/model catalog and changelog |
| Data use, logging, retention and region | Official privacy policy, API terms and data-processing terms |
| Availability and incidents | Official status page, then a dated test from the user's own account |
| Minimum account age and eligibility | Official account terms and regional eligibility documentation |

## Safe interpretation

- A catalog row is a discovery lead, not proof that a provider is free forever or currently available.
- "Operational" describes the catalog maintainer's probe method; it does not certify privacy, quality, tool calling, account eligibility, or production readiness.
- Free tiers may require identity or phone checks, be limited to testing, have shared quotas, or stop rather than fall back to paid usage.
- A listed model may not support the tool-call and streaming semantics required by a coding agent.
- Do not upload confidential source code or personal data until provider retention, training use, residency, and terms are understood.
