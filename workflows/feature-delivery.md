# Feature Delivery Workflow

1. Clarify the user outcome, constraints, non-goals, and acceptance criteria.
2. Inspect repository instructions, current Git state, existing architecture, ADRs, and working-tree changes.
3. For substantial changes, run system-design-architecture before implementation: map relevant boundaries, data flows, contracts, workload assumptions, non-functional requirements, alternatives, and operations.
4. Threat-model and perform a baseline security/privacy review before implementation when assets, trust boundaries, integrations, data, identity, or privileges are affected.
5. For user-facing changes, define user tasks, interaction states, accessibility requirements, and evidence-based UX hypotheses.
6. For AI changes, define model/agent/tool routing and an evaluation plan before release.
7. Propose UX/architecture options and obtain approval for material decisions.
8. Create a bounded implementation plan with task ownership, tests, independent reviews, and rollback.
9. Implement in small steps.
10. Run correctness, security, privacy, UX/accessibility, and AI evaluation checks as applicable.
11. Request an independent read-only review of the complete diff. Re-run affected checks and repeat the review after relevant fixes against the new exact head SHA.
12. Summarize evidence, limitations, unresolved risks, and remaining checks.
13. Obtain explicit approval before commit, push, merge, deploy, or other external/destructive action.

For trivial, isolated, reversible changes, use a short impact note instead of full architecture ceremony. Process must be proportional to risk.
