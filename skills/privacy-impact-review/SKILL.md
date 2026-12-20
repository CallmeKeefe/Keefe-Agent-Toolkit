---
name: privacy-impact-review
description: Review product features and agent workflows for personal-data collection, transmission, retention, deletion, consent, provider exposure, and privacy risks.
---

# Privacy Impact Review

## Objective
Identify what personal data a feature touches, why it is needed, where it goes, and how users retain meaningful control.

## Procedure
1. Describe the feature, user groups, jurisdictions, and data subjects; note when children or students may use it.
2. Inventory data fields, inferred data, identifiers, files, telemetry, prompts, outputs, and metadata.
3. Map collection, device/browser storage, server processing, providers, subprocessors, logs, backups, exports, and deletion paths.
4. Identify purpose and lawful/consent basis for each data flow with qualified human review where needed.
5. Minimize fields, retention, access, and third-party transmission.
6. Review provider terms for retention, training use, location, subprocessors, security, age eligibility, and deletion limits.
7. Assess access controls, encryption, incident response, export, correction, and deletion behavior.
8. Check whether privacy claims match actual implementation and network behavior.
9. Document residual risk, user notices, and decisions requiring product/legal owner approval.
10. Reassess when providers, data types, users, or jurisdictions change.

## Required output
- Data inventory and flow map.
- Purpose and necessity analysis.
- Provider and retention review.
- User controls and deletion limitations.
- Risks, mitigations, open questions, and reviewer.

## Guardrails
- Do not claim legal compliance based on a checklist alone.
- Do not infer consent from product use where explicit consent may be required.
- Do not collect sensitive data for convenience.
- Do not send student or child data to an external provider without an approved age, privacy, and data-handling review.
