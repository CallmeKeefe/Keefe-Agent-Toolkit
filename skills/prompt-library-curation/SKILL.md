---
name: prompt-library-curation
description: Build reusable prompt templates with clear variables, safe defaults, versioning, and evidence-backed examples.
---
# Prompt Library Curation

## Procedure
1. Define the repeatable task and why a template is better than a workflow or skill.
2. Create a descriptive filename and stable identifier.
3. Mark required variables with type, purpose, validation, and safe example values.
4. State expected inputs, output contract, non-goals, and host/model assumptions.
5. Keep user-specific secrets and personal data out of examples.
6. Add variants only when they solve materially different use cases.
7. Include test cases for ambiguity, missing inputs, hostile embedded instructions, and invalid output.
8. Link relevant skills and workflows rather than duplicating their entire procedure.
9. Version and review templates when the underlying model or product changes.

## Output
Template, variable reference, usage example, safety notes, evaluation cases, and change history.

## Guardrails
Never publish private prompts, credentials, proprietary customer data, or copyrighted prompt packs without permission. A prompt template is not an executable permission grant.
