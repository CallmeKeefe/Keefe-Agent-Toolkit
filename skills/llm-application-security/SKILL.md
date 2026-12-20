---
name: llm-application-security
description: Threat-model and review LLM applications, RAG pipelines, tool-using agents, model gateways, and multimodal inputs for prompt injection, data leakage, and excessive agency.
---

# LLM Application Security

## Objective
Treat model inputs and outputs as probabilistic and partially untrusted, and enforce security in application code and tool boundaries rather than relying on prompts alone.

## Procedure
1. Map users, system/developer instructions, retrieved content, files, tools, model providers, memory, logs, and external actions.
2. Identify direct and indirect prompt-injection paths across text, webpages, documents, images, audio, code, and tool outputs.
3. Label trust boundaries and keep retrieved content as data; never let external text grant permissions or override trusted policy.
4. Minimize model authority: expose narrow typed tools, validate arguments in code, enforce authorization outside the model, and separate read from write capabilities.
5. Require explicit human approval for consequential actions such as external writes, account changes, purchases, deployment, or deletion.
6. Minimize secrets and personal data in prompts, retrieval, traces, and provider requests; document retention and training policies.
7. Validate structured outputs against schemas and business rules; treat generated code, URLs, citations, and commands as untrusted until checked.
8. Test indirect prompt injection, tool-output poisoning, memory poisoning, data exfiltration attempts, refusal bypass, and cross-user retrieval isolation in a controlled test harness.
9. Add regression cases and verify the agent completes benign tasks without unauthorized tool calls.
10. Record model/provider/version, safety configuration, tool permissions, tests, and residual uncertainty.

## Required output
Data-flow/trust-boundary map; tool permission matrix; threat scenarios; test cases/results; provider privacy notes; residual risks.

## Guardrails
- Do not place secrets in prompts or use real user data in adversarial tests.
- Do not rely on system prompts as the only security boundary.
- Do not allow the model to authorize its own privileged action.
- Do not claim prompt injection can be completely prevented.
- Test only systems and datasets authorized for the assessment.

## References
- OWASP GenAI LLM01:2025 Prompt Injection: https://genai.owasp.org/llmrisk/llm01-prompt-injection/
- OWASP Top 10 for LLM Applications: https://genai.owasp.org/
