---
name: research-and-source-verification
description: Perform web and documentation research with source discovery, primary-source preference, claim verification, freshness checks, and uncertainty labels. Use for current technical research or evidence-backed recommendations.
---

# Research and source verification

## Research loop

1. Turn the request into answerable questions and decision criteria.
2. Search official documentation, specifications, release notes, and canonical repositories first.
3. Use secondary sources to discover context, alternatives, and independent corroboration.
4. Open sources; do not rely on search snippets for consequential claims.
5. Check publication/update date, version, scope, and whether the source directly supports the claim.
6. Cross-check important claims with a second independent source where possible.
7. Record exact URL, access date, version/revision, and supported claim.
8. Separate findings from recommendation and state remaining unknowns.

## Evidence labels

- Verified: directly supported by a primary source or reproducible test.
- Corroborated: supported by multiple credible independent sources.
- Inferred: reasonable interpretation, not directly stated.
- Assumption: temporary premise requiring confirmation.
- Unknown: insufficient evidence.

Do not call a claim verified merely because multiple sites repeat the same upstream statement.

## Technical project evaluation

For skills, plugins, MCP servers, APIs, and models, verify official source and maintainer, latest release and supported versions, license at the exact files/revision to be reused, installation requirements, supported hosts and operating systems, permissions and external data flow, maintenance activity, known limitations, and test evidence.

## Search efficiency

Use targeted queries and bounded result counts. Search one capability category at a time. Stop when decision criteria are satisfied; do not collect links for their own sake. Prefer a concise source table over a long unranked list.

For each recommendation state what it does, when to use it, setup cost, access required, risk, evidence status, and source. Never invent benchmark results, stars, prices, model availability, or compatibility.
