---
name: sql-injection-prevention
description: Review database access for SQL injection and unsafe query construction, prioritizing parameterized queries, safe query builders, and least-privilege database roles.
---

# SQL Injection Prevention

## Objective
Keep untrusted values separate from SQL syntax and minimize database privileges.

## Procedure
1. Inventory database drivers, ORMs, query builders, stored procedures, raw SQL, and dynamic query construction.
2. Trace all untrusted values into query parameters, identifiers, sort expressions, filters, and stored procedure internals.
3. Require parameterized queries or safe ORM APIs for values; never concatenate user-controlled values into SQL.
4. For identifiers or sort directions that cannot be bound, use a fixed allowlist mapping to known schema elements.
5. Inspect stored procedures and dynamic SQL inside them; parameterizing only the outer call is insufficient.
6. Use database roles with only the required schema/table/operation privileges; separate read-only and migration identities.
7. Check tenant and record ownership constraints independently of injection protection.
8. Add unit/integration tests that verify parameters remain data, invalid identifiers are rejected, and least-privilege behavior is preserved.
9. Review query logs and error handling for accidental exposure of secrets or sensitive records.

## Required output
Query inventory; risky construction sites; parameterization evidence; role/privilege review; tests; remediation and residual risk.

## Guardrails
- Use isolated test databases and synthetic data only.
- Do not run destructive queries or intrusive database probes.
- Do not treat input validation as a replacement for parameterization.
- Do not print database credentials or sensitive query parameters.

## References
- OWASP SQL Injection Prevention Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
- OWASP Input Validation Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html
