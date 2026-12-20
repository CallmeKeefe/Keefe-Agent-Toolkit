---
name: authorization-access-control
description: Audit and design server-enforced authorization, role boundaries, resource ownership, tenant isolation, and least-privilege permissions.
---

# Authorization and Access Control

## Objective
Ensure every sensitive operation checks whether the authenticated principal may perform that action on that specific resource.

## Procedure
1. Inventory roles, permissions, resources, tenants, ownership rules, and privileged operations.
2. Identify every route, server action, API method, background job, and data access path.
3. Enforce authorization on trusted server-side boundaries; never rely on hidden UI controls or client-supplied role claims.
4. Prefer deny-by-default policies and least privilege. Separate authentication (who) from authorization (allowed to do what).
5. Check object-level ownership and tenant scoping for reads, writes, exports, deletes, and bulk operations.
6. Review role changes, invitation flows, admin impersonation, service accounts, and privilege escalation paths.
7. Validate CORS and CSRF policy against actual origins and credential requirements; avoid wildcard credentialed access.
8. Create a role/action/resource matrix and negative tests for anonymous, wrong-role, wrong-owner, and cross-tenant access.
9. Record residual risk and any policy that requires product-owner approval.

## Required output
Access-control matrix; route coverage; negative-test results; findings and remediations; untested boundaries.

## Guardrails
- Do not use production accounts or data for unauthorized tests.
- Do not infer permission from a valid identifier or a successful frontend navigation.
- Do not grant broad admin privileges as a workaround.
- Never expose personal records in test output.

## References
- OWASP Top 10 A01 Broken Access Control: https://top10.owasp.org/2025/A01_2025-Broken_Access_Control/
- OWASP Authorization Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html
