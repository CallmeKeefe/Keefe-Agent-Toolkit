---
name: deployment-environment-testing
description: Verify local, preview, staging, and production deployments using authorized logs, health checks, browser journeys, and environment-aware test gates.
---
# Deployment and Environment Testing

## Procedure
1. Identify the target environment and classify it as local, preview, staging, or production.
2. Confirm authorization, allowed actions, data sensitivity, and whether the target is isolated from real users.
3. Inspect deployment metadata: commit SHA, build status, environment variable names only, runtime, region, domains, and deployment age.
4. For local testing, verify the server process, bind address, port, health route, and readiness before browser testing.
5. For hosted testing, use the platform's authenticated deployment inspection and runtime logs; verify the exact deployment URL and commit.
6. Run read-only health checks first, then approved synthetic user journeys.
7. Check browser console, failed network requests, server logs, API responses, headers, redirects, caching, and runtime errors.
8. Verify environment parity and call out differences in database, secrets, feature flags, and provider configuration.
9. Test rollback/readiness procedures as documentation or in a disposable environment; never trigger a production rollback without approval.
10. Produce an environment matrix with evidence, exact timestamps, commit, test result, and limitations.

## Guardrails
- A Vercel MCP connection does not grant access to a user's local machine; local access requires local terminal/filesystem permissions and a reachable local server.
- A browser MCP can inspect only the browser/session it is authorized and configured to control.
- Do not change production settings, environment variables, DNS, domains, deployments, or data without explicit approval.
- Never claim production safety based only on preview tests.
