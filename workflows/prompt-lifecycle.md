# Prompt Lifecycle

1. Define the target task, user, model/host, and measurable outcome.
2. Separate trusted instructions from untrusted documents, retrieved text, and tool output.
3. Create a versioned prompt with typed variables and a clear output contract.
4. Include representative normal, ambiguous, missing-data, and adversarial test cases.
5. Establish a baseline using the same model/settings and evaluation set.
6. Change one meaningful prompt factor at a time where practical.
7. Compare factuality, task success, safety, consistency, latency, and cost.
8. Inspect regressions and document known failure modes.
9. Version, review, and roll back when a model or host update changes behavior.
10. Never use a prompt as a substitute for application authorization or validation.
