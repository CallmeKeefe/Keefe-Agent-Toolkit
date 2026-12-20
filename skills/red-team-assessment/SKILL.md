---
name: red-team-assessment
description: Plan a bounded, non-destructive security assessment of systems the user owns or is explicitly authorized to test, with written scope and evidence-based findings.
---

# Authorized Red-Team Assessment

## Objective
Evaluate defensive controls through a controlled assessment, without exceeding the written authorization or disrupting systems.

## Entry conditions
1. Confirm asset owner, written authorization, target identifiers, dates, allowed test methods, excluded systems, data-handling rules, emergency contact, and stop conditions.
2. If scope or authorization is missing or ambiguous, stop at a tabletop threat model and request clarification.
3. Prefer local labs, intentionally vulnerable training apps, staging systems, and synthetic accounts.
4. Agree on non-destructive test intensity, rate limits, and prohibited actions before testing.

## Procedure
1. Translate the threat model into testable security hypotheses.
2. Prioritize authentication, authorization, input handling, data isolation, configuration, dependency exposure, and AI trust boundaries.
3. Use passive review and safe validation first; avoid persistence, credential harvesting, destructive payloads, denial-of-service, lateral movement, or accessing real user data.
4. For each test, record expected control, safe test method, observed result, timestamp, and evidence with sensitive data redacted.
5. Stop immediately if unexpected access, service instability, or sensitive data exposure occurs; notify the owner through the agreed channel.
6. Validate fixes using the same harmless test case.
7. Deliver prioritized findings and residual risks.

## Required output
Authorization/scope record; rules of engagement; test matrix; findings with evidence and severity; remediation; retest status; exclusions.

## Guardrails
- Only assess assets explicitly owned by the user or covered by written permission.
- Assess only assets and test cases listed in the written rules of engagement. Stop when a newly discovered asset, account, or service is encountered unless the owner separately authorizes it in writing.
- No stealth, persistence, destructive testing, social engineering, credential theft, malware, or denial-of-service.
- Do not access, retain, or publish third-party data.
- Never describe an assessment as a certification or guarantee.

## References
- OWASP Web Security Testing Guide: https://owasp.org/www-project-web-security-testing-guide/
- NIST SP 800-115: https://csrc.nist.gov/pubs/sp/800/115/final
