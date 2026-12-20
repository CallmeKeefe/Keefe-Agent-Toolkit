# MCP and Connector Evaluation

Evaluate an external integration before installing or authorizing it.

## User task
{{TASK}}

## Candidate
{{INTEGRATION_NAME_AND_SOURCE}}

## Evaluate
- Canonical publisher, repository, release, license, maintenance, and security policy
- Host and operating-system compatibility
- Tool inventory and exact read/write/delete/deploy/publish capabilities
- Authentication method, scopes, and revocation
- Data sent, received, retained, logged, and processed by third parties
- Local code execution, install scripts, dependencies, and network destinations
- Pricing, quotas, rate limits, and service availability
- Alternatives: native connector, MCP, API/SDK, CLI, or manual export

## Output
- Fit for the task
- Verified sources and version/date
- Permission and data-flow matrix
- Risk rating with rationale
- Setup and test plan
- Cost/eligibility caveats
- Revocation steps
- Recommendation: adopt, test, defer, or reject

Do not install, authenticate, or authorize the integration. A registry listing or marketplace badge is not a security endorsement.
