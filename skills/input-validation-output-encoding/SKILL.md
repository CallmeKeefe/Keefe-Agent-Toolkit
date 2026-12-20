---
name: input-validation-output-encoding
description: Define server-side syntactic and semantic validation, canonicalization, size limits, safe file handling, and context-aware output encoding for untrusted data.
---

# Input Validation and Output Encoding

## Objective
Validate data against business rules at trust boundaries while preserving safe handling for every output context.

## Procedure
1. Enumerate inputs from users, APIs, webhooks, files, databases, queues, and external providers.
2. Define per-field type, format, allowed range, length, cardinality, encoding, and business semantics.
3. Validate on the server even when client-side validation exists; reject unexpected structures and unknown fields where appropriate.
4. Normalize/canonicalize before validation where the format requires it; guard against double-decoding and Unicode ambiguity.
5. Apply request body, file size, pagination, recursion, and processing-time limits to reduce resource exhaustion.
6. Treat file uploads as untrusted: verify content type/signature, constrain size, rename safely, store outside executable web roots, and control access.
7. Separate validation from authorization: a valid account ID does not prove the caller owns the record.
8. Encode data at the output sink for its exact context; use parameterized database APIs for SQL.
9. Add boundary, malformed, oversized, Unicode, null, and business-rule tests.
10. Document intentional exceptions and downstream consumers.

## Required output
Input inventory; validation schema/rules; output-context map; negative test results; uncovered inputs and residual risks.

## Guardrails
- Do not use broad deny-lists as the primary security control.
- Do not strip characters in ways that silently corrupt legitimate user content.
- Do not trust client validation or MIME headers alone.
- Do not claim all inputs are validated without mapping the actual server entry points.

## References
- OWASP Input Validation Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html
- OWASP Secure Code Review Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Secure_Code_Review_Cheat_Sheet.html
