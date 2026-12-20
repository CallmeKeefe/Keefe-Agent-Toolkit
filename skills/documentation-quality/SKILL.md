---
name: documentation-quality
description: Audit and improve technical documentation for accuracy, completeness, navigation, examples, accessibility, and consistency with the actual codebase.
---

# Documentation Quality

## Objective
Keep documentation useful, accurate, and verifiable against the current implementation.

## Procedure
1. Identify the audience, task, supported version, and document owner.
2. Compare claims, commands, paths, configuration, and examples with the current source.
3. Check prerequisites, setup, common workflows, troubleshooting, and recovery steps.
4. Verify internal links, anchors, external URLs, and version references.
5. Check consistency across README, guides, API references, changelog, and architecture records.
6. Ensure examples are minimal, safe, and do not contain real credentials or private data.
7. Add expected output and explain common failure modes where useful.
8. Check headings, tables, alt text, code formatting, and readability.
9. Mark unverified examples and version-sensitive instructions explicitly.

## Required output
- Files and audience reviewed.
- Accuracy and navigation findings.
- Broken links or stale examples.
- Recommended edits and verification evidence.
- Unverified claims that require owner input.

## Guardrails
- Do not invent features or claim a command was tested when it was not.
- Do not silently change product or security policy while editing docs.
- Do not copy third-party documentation passages without permission and attribution.
