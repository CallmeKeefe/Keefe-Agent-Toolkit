---
name: factuality-and-citation-audit
description: Audit AI-generated research and technical answers for unsupported claims, fabricated citations, source mismatch, stale facts, and missing uncertainty.
---

# Factuality and Citation Audit

## Objective
Determine whether material claims in an AI-generated answer are supported by the cited evidence and appropriately qualified.

## Procedure
1. Identify the answer's purpose, audience, time sensitivity, and claims that could change a decision.
2. Break the answer into atomic factual claims; separate facts, interpretations, assumptions, and recommendations.
3. Extract every citation and open the source where access is available.
4. Verify that each source exists, is authoritative for the claim, is current enough, and directly supports the exact statement.
5. Check dates, versions, units, geography, scope, and whether a source describes current behavior or a plan/preview/deprecated feature.
6. Identify unsupported claims, fabricated references, citation laundering, overgeneralization, incorrect quotations, and claims stronger than the source.
7. Check whether tool/test results are described accurately; distinguish inspected, configured, tested, and unverified.
8. Add missing caveats and uncertainty labels; remove claims that cannot be supported.
9. Re-check the revised answer claim by claim and produce a concise audit table.

## Required output
- Claim and original wording.
- Verdict: Supported / Partially supported / Unsupported / Contradicted / Unverifiable.
- Source and exact supporting passage or artifact.
- Reason and severity.
- Corrected wording or removal recommendation.
- Remaining unknowns and checked date.

## Guardrails
- Do not invent citations, page numbers, quotes, test results, or source content.
- Do not treat a search snippet or model-generated summary as sufficient evidence for a consequential claim.
- Do not claim that a citation supports a statement unless the source was inspected.
- Preserve uncertainty where evidence is incomplete or sources conflict.
- Do not rewrite a factual claim to sound more certain than the evidence permits.
