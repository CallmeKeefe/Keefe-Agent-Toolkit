# Skill Card — secrets-management

- Name: `secrets-management`
- Owner / maintainer: Keefe Agent Toolkit community contribution (harshalbane)
- Version / revision: Unreleased (proposed for CallmeKeefe/Keefe-Agent-Toolkit#6)
- License: MIT (original first-party guidance; no upstream text copied)
- Purpose: Audit and design application secrets lifecycles, storage, rotation, redaction, secret scanning, and client-exposure boundaries without accessing or printing real credentials.
- Intended users and hosts: Developers, security reviewers, and AI coding agents using portable Agent Skills (host-specific discovery remains unverified until tested).
- Trigger examples:
  - "Review how our backend loads, rotates, and redacts API keys and database credentials across local dev, staging, and production without using real values."
  - "Check whether any server-only environment variables could leak into our frontend bundle or structured logs."
- Non-trigger examples:
  - "Review GitHub Actions `pull_request_target` triggers and SHA-pin our third-party actions." (Route to `secure-ci-cd-supply-chain`.)
  - "Rotate this real production token for me right now." (Requires owner execution and explicit approval; never handle live tokens.)
- Inputs and outputs:
  - Inputs: configuration templates, code references, `.gitignore` rules, logging/build configs, secret-scanning metadata (no live secret values).
  - Outputs: secret metadata inventory, prioritized findings, logging/client-exposure gaps, rotation/revocation checklist, scanning coverage limitations, remediation plan.
- Required tools: None required beyond standard text/file reading.
- Declared permissions: local read (metadata/config/code references only); no local write, network, shell, external read, external write, or deployment permission required.
- Data accessed or transmitted: Secret names, schemas, and control configurations only; never real secret values, tokens, cookies, or private keys.
- Supporting files: none (self-contained `SKILL.md` and `skill-card.md`; evaluation cases in `evals/secrets-management-skill-evaluation.json`).
- Sources and provenance: Original procedure informed by OWASP Secrets Management Cheat Sheet (https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), NIST SP 800-57 Part 1 Rev. 5 (https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final), and NIST SSDF (https://csrc.nist.gov/Projects/ssdf). Checked 2026-12-21; linked only, no upstream text copied.
- Known limitations: Static review cannot inspect external vaults, runtime memory, uninspected branches, or historical backups. Pattern-based secret scanners have false negatives and false positives. Removing a secret from git history never substitutes for revocation/rotation.
- Security scan: Pending CI NVIDIA SkillSpector static-only report; local `tests/validate_skills.py`, `tests/scan_skills.py --all`, and unit test results recorded in the pull request.
- Human review: Pending maintainer review.
- Evaluation: Proposed cases in `evals/secrets-management-skill-evaluation.json`; baseline/treatment runs not yet executed.
- Compatibility: unverified (portable Markdown format validated only by repository metadata checks).
- Approval: Pending maintainer decision.

Do not claim a permission, test, evaluation, or compatibility status without evidence.
