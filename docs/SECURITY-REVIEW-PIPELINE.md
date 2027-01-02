# Skill Trust and Security Review Pipeline

This repository uses a layered, evidence-producing process inspired by NVIDIA's public Verified Skills workflow and Microsoft's published Agent Skills guidance. This is not an NVIDIA/Microsoft certification or endorsement.

## Trust is not one score

| Gate | Question | Evidence |
|---|---|---|
| Provenance | Do we know who authored this and whether redistribution is allowed? | Source, revision, author, license, notices |
| Static security | Does the package contain suspicious instructions, code, dependencies, secrets, or hidden content? | Local static report and NVIDIA SkillSpector report |
| Human semantic review | Do instructions and supporting files match declared purpose and permissions? | Reviewer checklist and findings |
| Quality evaluation | Does the skill improve task outcomes without regressions or unsupported claims? | Baseline/treatment evaluation report |
| Publication integrity | Is the published artifact the revision that was reviewed? | Commit SHA, PR checks, release checksum/signature when configured |

A metadata check is not a security review. A clean scan is not proof of quality. A successful evaluation is not proof that a package is malware-free.

## Automated checks

CI runs skill metadata validation, repository-specific static hygiene checks, scanner unit tests, and NVIDIA SkillSpector in static-only mode across the skill tree. The recursive scan limit is configured to 100 and incomplete scans fail. Compare the scanner's reported count with the current `skills/*/SKILL.md` inventory on every run; do not hard-code an old skill count into the security report.

The local scanner never executes scanned files. It is a transparent heuristic layer, not antivirus and not a replacement for SkillSpector.

SkillSpector is installed at a pinned package version in CI. Its report is retained as a workflow artifact. Static-only mode avoids sending skill contents to an LLM provider. NVIDIA documents that semantic analysis can transmit eligible file contents to the configured provider; dependency lookups may send package names and versions to OSV.dev.

## Review the complete package

Review SKILL.md plus scripts, references, assets, binaries, archives, symlinks, manifests, lockfiles, lifecycle scripts, dependencies, MCP declarations, hooks, commands, plugin manifests, network destinations, environment variables, filesystem scopes, credentials, agent memory, persistence, logging, and outbound transmission.

There are two execution surfaces: instructions inside an agent's context, and developer-side code that may run during installation, tests, hooks, or package lifecycle events.

## Severity and merge policy

- Critical: likely credential theft, secret exfiltration, hidden executable payload, or severe unauthorized access. Block.
- High: dangerous command behavior, hidden/bidirectional content, instruction hierarchy manipulation, path escape, or material permission mismatch. Block pending remediation.
- Medium: scripts, network access, credential/environment access, binaries, uncertain dependencies, or incomplete coverage. Require human review and explicit disposition.
- Low/Info: quality or documentation suggestions. Track without blocking unless correctness is affected.

Do not silently suppress findings. An accepted exception must include the rule, file, rationale, owner, date, expiry/re-review condition, and compensating control. Critical findings cannot be treated as routine exceptions.

## Hallucination and quality controls

Security scanners do not detect every hallucination. Evaluation cases should test fabricated commands, APIs, versions, pricing, compatibility claims, citations that do not support claims, false test claims, and omitted uncertainty.

For current technical claims, require primary-source URLs and checked dates. For procedural skills, require reproducible examples and explicit untested areas. Do not publish benchmark scores until evaluation was actually run.

## Run locally

~~~powershell
python tests/validate_skills.py
python tests/scan_skills.py --all
python -m unittest discover -s tests -p "test_*.py"
~~~

Install the specialist scanner in a Python 3.12–3.15 environment:

~~~powershell
python -m pip install "skillspector==2.14.0"
skillspector --version
skillspector scan skills/ --recursive --no-llm --format markdown
~~~

Use the exact scanner version/options recorded by CI. Check official NVIDIA documentation before changing the pin.

## Limitations

- No static scanner can prove a package harmless.
- Heuristics can produce false positives and miss novel behavior.
- Semantic analysis is model-assisted and can be wrong; it may transmit content externally.
- The local scanner does not execute code, perform dynamic sandboxing, or verify every dependency.
- First-party skills are primarily Markdown instructions; that does not make them automatically trustworthy.
- A review applies only to the exact commit and file set inspected.
