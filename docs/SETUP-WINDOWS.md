# Windows Setup

For the complete beginner walkthrough, use [SETUP-AND-USAGE.md](SETUP-AND-USAGE.md). This page keeps the Windows-specific quick reference.

This guide targets Windows 10/11 and a modest PC. It intentionally avoids requiring an Android emulator or multiple browser sessions.

## 1. Prerequisites

- Git
- Python 3 (only needed for metadata validation)
- The agent CLI or desktop app you already use
- Node.js only when a selected MCP server or browser tool requires it

Check versions:

```powershell
git --version
python --version
node --version
```

Do not install Node, Python, browser engines, or plugins just because they appear in this repository. Install only what a task needs.

## 2. Clone

```powershell
cd $HOME\Documents
git clone https://github.com/CallmeKeefe/Keefe-Agent-Toolkit.git
cd Keefe-Agent-Toolkit
```

## 3. Validate

```powershell
python tests/validate_skills.py
```

This checks metadata and folder conventions only. It does not prove runtime compatibility.

## 4. Use selected skills

The canonical source folders are under skills/. Copy only selected skill folders to the directory supported by your agent.

- Claude Code: consult current Claude Code skills documentation.
- Cline: use the Skills interface and current Cline documentation.
- Codex: use current Codex skills/plugin documentation.
- Other hosts: verify their current paths and supported format.

## 5. Resource-aware browser testing

- Start with one Chromium browser session.
- Avoid parallel browser workers unless necessary.
- Close unrelated browser tabs and heavy applications.
- Prefer a real Android phone connected to the PC for final mobile checks if available.
- Use viewport emulation for broad coverage, but report it as emulation.
- Defer Android Studio emulator installation unless a specific test requires it.

## 6. Credentials

Do not put credentials in repository files. Use the host's secure authentication flow or environment-variable/secret-manager support. Never paste a token into a committed JSON config.
