# Setup and Usage Guide

This is the beginner path from cloning the repository to using selected skills. Commands are written for Windows PowerShell unless stated otherwise. Do not install every tool in the catalog.

## 1. Prerequisites

Install Git. Install Node.js only if the selected host, skill installer, or MCP server requires it.

Check what is already available:

```powershell
git --version
node --version
npm --version
```

If a command is not recognized, install the official tool from its maintainer. Restart the terminal after installation.

## 2. Clone the toolkit

```powershell
cd $HOME\Documents
git clone https://github.com/CallmeKeefe/Keefe-Agent-Toolkit.git
cd Keefe-Agent-Toolkit
```

Update later:

```powershell
git pull
```

## 3. Inspect and validate

```powershell
Get-ChildItem
python tests/validate_skills.py
```

The validator checks skill metadata and folder conventions. It does not prove runtime compatibility or skill quality.

## 4. Install selected first-party skills

Do not install every skill globally. Choose only what the current project needs.

### Claude Code

User-level skills are commonly stored under:

```text
%USERPROFILE%\.claude\skills\
```

Project-level skills are commonly stored under:

```text
<project>\.claude\skills\
```

Example: install model routing and context management for your user account:

```powershell
$dest = "$HOME\.claude\skills"
New-Item -ItemType Directory -Force "$dest\model-routing" | Out-Null
Copy-Item ".\skills\model-routing\SKILL.md" "$dest\model-routing\SKILL.md"
New-Item -ItemType Directory -Force "$dest\context-and-memory" | Out-Null
Copy-Item ".\skills\context-and-memory\SKILL.md" "$dest\context-and-memory\SKILL.md"
```

Restart or start a new Claude Code session. Check the current Claude Code skills documentation if the host version uses a different directory or format.

### Cline

Use Cline's Skills interface and import or copy the selected skill folders according to its current documentation. Do not assume Claude Code's folder path is also Cline's path.

### Codex

Use the current Codex skill/plugin documentation. If using a supported Agent Skills directory, copy only the selected skill folder. Host-specific plugin manifests are not interchangeable with Claude Code plugins.

### Gemini CLI / Antigravity / other hosts

Check the current official host documentation first. Gemini CLI is a transition-sensitive target; do not rely on old paths without checking the current migration guidance.

## 5. Install Ponytail and Caveman from their maintainers

These are third-party projects. The toolkit documents them but does not bundle their plugin code. Install from the canonical repositories only.

### Ponytail

Official source: https://github.com/DietrichGebert/ponytail

For Claude Code, the upstream README currently documents:

```text
/plugin marketplace add DietrichGebert/ponytail
/plugin install ponytail@ponytail
```

Send each command as a separate prompt. Then check the upstream README for current supported hosts, commands, permissions, and update instructions. Ponytail reduces unnecessary code and over-engineering; it must not remove security, validation, accessibility, error handling, or required tests.

### Caveman

Official source: https://github.com/JuliusBrussee/caveman

The upstream site currently documents:

```powershell
npx skills add JuliusBrussee/caveman -g
```

Review the installer output and selected files before accepting changes. Caveman is a response-style/token-efficiency skill. It does not by itself reduce input tokens, tool schemas, or large tool outputs. Preserve technical meaning and exact commands/errors.

Do not install both styles globally by default. Test them separately first; if both are enabled, verify that their instructions do not conflict.

## 6. Add tools and MCP servers only when needed

A skill cannot create tool access. MCP servers and plugins must be configured in the agent host and authorized by the relevant account.

For every integration:
1. Start from the official registry or maintainer repository.
2. Check exact package, version, license, permissions, data flow, and update process.
3. Begin with read-only access.
4. Never commit tokens or passwords.
5. Test using a harmless project or sample.
6. Enable write permissions only for a specific task.
7. Require confirmation before deployment, deletion, publishing, spending, or permission changes.

See [MCP-CATALOG.md](MCP-CATALOG.md), [CONNECTOR-MATRIX.md](CONNECTOR-MATRIX.md), [PLUGIN-CATALOG.md](PLUGIN-CATALOG.md), and [EXTENSION-ARCHITECTURE.md](EXTENSION-ARCHITECTURE.md). For host-specific setup, see [adapters/README.md](../adapters/README.md).

## 7. Use prompts and specialist roles

Copy and adapt templates from [prompts/README.md](../prompts/README.md). Use a specialist role from [agents/README.md](../agents/README.md) only when the task has a bounded responsibility and output contract. Prompts and role files do not grant tool permissions.

## 8. Use skills in a task

Example request:

```text
Use model-routing and research-and-source-verification.
Compare two current documentation approaches. Prefer primary sources.
Return a concise evidence table and list what remains unknown.
Do not install anything or change files.
```

For coding:

```text
Use repo-reconnaissance, plan-before-build, implementation-and-tests, and code-review.
Inspect the current branch and working tree first. Plan before editing.
Make the smallest complete change. Run relevant tests and report exact results.
Do not deploy or merge without my explicit approval.
```

For long sessions:

```text
Use context-and-memory. Read the project index and current task.
Before ending, update the handoff with decisions, changed files, verification,
unverified items, blockers, and the next action. Never store secrets.
```

## 9. Keep the toolkit updated

```powershell
cd $HOME\Documents\Keefe-Agent-Toolkit
git pull
python tests/validate_skills.py
```

Review the changelog and compatibility matrix. Re-test skills after host upgrades.

## 10. Low-resource Windows setup

On a modest PC, use one coding agent and one browser session at a time. Avoid local Android emulators unless necessary. Prefer selective file reads, bounded searches, and remote CI for heavy test jobs. Do not run multiple broad subagents that inspect or edit the same files.


## 11. Review skill packages for security

The repository CI workflow runs the local static checks and NVIDIA SkillSpector. To run the same checks locally, use Python 3.12–3.15:

~~~powershell
python tests/validate_skills.py
python tests/scan_skills.py --all
python -m unittest discover -s tests -p "test_*.py"
python -m pip install "skillspector==2.14.0"
skillspector scan skills/ --recursive --max-skills 100 --no-llm --fail-on-incomplete --format markdown
~~~

The no-LLM option avoids sending skill contents to a model provider. Read docs/SECURITY-REVIEW-PIPELINE.md before using semantic analysis or installing an unfamiliar skill. A clean scan is not a guarantee that a package is safe.
