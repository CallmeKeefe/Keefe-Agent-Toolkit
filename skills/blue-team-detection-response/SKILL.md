---
name: blue-team-detection-response
description: Design defensive security monitoring, alert triage, incident containment planning, evidence preservation, recovery, and post-incident improvements.
---

# Blue-Team Detection and Response

## Objective
Help defenders detect and respond to security events while preserving privacy, evidence integrity, and service availability.

## Procedure
1. Identify critical assets, threat scenarios, telemetry sources, owners, retention rules, and legal/privacy constraints.
2. Define high-value signals for authentication anomalies, privilege changes, access-control failures, suspicious deployments, dependency alerts, secret exposure, and unusual data access.
3. Design structured logs with timestamps, correlation IDs, actor/action/outcome, and redaction; never log passwords, tokens, or unnecessary personal data.
4. Map detections to an incident severity model, escalation owner, response time, and false-positive review.
5. Prepare containment options with reversibility and business impact; require human approval for account suspension, credential rotation, deletion, or service isolation.
6. Preserve relevant logs and metadata with access controls and integrity safeguards; avoid collecting unrelated user content.
7. Coordinate remediation, recovery, credential rotation, and verification with system owners.
8. Conduct a blameless post-incident review and turn lessons into tested controls and runbooks.
9. Exercise playbooks using tabletop scenarios or synthetic events.

## Required output
Telemetry map; detection rules at conceptual level; triage checklist; escalation matrix; containment options; evidence handling; recovery and lessons learned.

## Guardrails
- Do not access logs or accounts outside authorization.
- Never expose secrets or personal information in alerts or reports.
- Containment actions are advisory only. A system owner must approve and perform any account suspension, credential rotation, service isolation, deletion, or production change.
- Distinguish observed facts, hypotheses, and unknowns.
- Avoid claims that monitoring detects every attack.

## References
- NIST SP 800-61 Rev. 3: https://csrc.nist.gov/pubs/sp/800/61/r3/final
- OWASP Logging Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html
