# Evidence and Provenance Standard

Every report, review, or research task should make it possible for another person to trace important conclusions.

## Required record

For each material claim, record:
- claim;
- status: Verified / Inferred / Assumption / Recommendation / Unknown;
- source URL, file path, command output, or test artifact;
- date checked;
- scope and limitations.

## Source hierarchy

Prefer:
1. The actual repository, file, commit, test output, or service state relevant to the task.
2. Official product documentation and official source repositories.
3. Standards bodies and primary technical specifications.
4. Maintainer-authored release notes and issue discussions.
5. Reputable secondary sources.
6. Community discussions as leads, not sole proof for consequential claims.

## Conflict handling

If sources disagree:
- quote the disagreement briefly;
- prefer the more authoritative and current source for the specific claim;
- state what remains unresolved;
- do not silently select the convenient answer.

## Test reporting

A test result must include the exact command, environment, result, and limitations. “Not run” is not “passed”. “No issue found in this limited review” is not “secure”.
