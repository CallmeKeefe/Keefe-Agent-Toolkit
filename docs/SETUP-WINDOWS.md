# Windows Setup

This guide targets Windows 10/11 and a modest PC. It intentionally avoids requiring an Android emulator or multiple browser sessions.

## 1. Prerequisites

- Git
- Python 3 (only needed for the metadata validation script)
- The agent CLI or desktop app you already use
- Node.js only when a selected MCP server or browser tool requires it

Check versions before installing anything:

```powershell
git --version
python --version
node --version
```

Do not install Node, Python, browser engines, or plugins just because they appear in this repository. Install only what a task needs.

## 2. Clone the toolkit

```powershell
git clone https://github.com/CallmeKeefe/Keefe-Agent-Toolkit.git
cd Keefe-Agent-Toolkit
```

The URL will become valid after the GitHub repository is created and pushed.

## 3. Use the canonical skills

The canonical source folders are under `skills/`. Copy only selected skill folders to the skill location supported by your agent.

- Claude Code: follow the current [Claude Code skills documentation](https://docs.anthropic.com/en/docs/claude-code/skills).
- Cline: open the Skills interface and follow [Cline Skills documentation](https://docs.cline.bot/customization/skills).
- Gemini CLI: use `.gemini/skills/` or the documented `.agents/skills/` alias; see [Gemini CLI Skills](https://geminicli.com/docs/cli/skills/).

Avoid copying the entire toolkit into every project if you only need a few skills. Keep the canonical repository as the update source.

## 4. Validate this repository

```powershell
python tests/validate_skills.py
```

This checks basic metadata and folder conventions only. It does not prove that an agent will discover or correctly follow a skill.

## 5. Resource-aware browser testing

On a low-memory PC:
- Start with one Chromium browser session.
- Avoid parallel browser workers unless necessary.
- Close unrelated browser tabs and heavy applications.
- Prefer a real Android phone connected to the PC for final mobile checks if one is available.
- Use browser viewport emulation for broad coverage, but report it as emulation.
- Defer Android Studio emulator installation unless a specific test requires it.

## 6. Credentials

Do not put credentials in repository files. Use the host's secure authentication flow or environment-variable/secret manager support. Never paste a token into a committed JSON config.
