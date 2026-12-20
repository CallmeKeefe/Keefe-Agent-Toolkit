# Plugin and Host Extension Catalog

Plugins are host-specific packages. A Claude Code plugin does not automatically install in Cline or Gemini CLI. The links below are upstream entry points, not bundled copies.

## Candidate integrations

| Project / plugin | Purpose | Source | Status |
|---|---|---|---|
| Superpowers | Structured brainstorming, planning, TDD, debugging, review | https://github.com/obra/superpowers | Candidate; upstream install preferred |
| Matt Pocock Skills | Engineering and productivity skill collection | https://github.com/mattpocock/skills | Candidate; upstream install preferred |
| Chrome DevTools MCP plugin | Browser debugging, performance, and companion skills | https://github.com/ChromeDevTools/chrome-devtools-mcp | Candidate; supports host-specific plugin installation |
| Figma | Design context and design-to-code workflows | https://claude.com/marketplace/plugins | Use only when real Figma assets exist |
| Vercel | Hosting and deployment context | https://claude.com/marketplace/plugins | Use only for Vercel projects |
| Cloudflare | Cloudflare product and infrastructure workflows | https://claude.com/marketplace/plugins | Use only for Cloudflare projects |
| Supabase | Database and backend management | https://claude.com/marketplace/plugins | Use only for Supabase projects |
| Atlassian | Jira/Confluence workflows | https://claude.com/marketplace/plugins | Use only when the account uses Atlassian |
| Cline MCP Marketplace | Discover host-compatible MCP servers | https://cline.bot/mcp-marketplace | Marketplace is discovery, not a safety guarantee |
| Gemini CLI extensions | Host-native extension system | https://geminicli.com/docs/extensions/ | Use Gemini-native packaging |
| Codex plugins | Host-native plugin system | https://developers.openai.com/codex/plugins/ | Verify current client/version support |

Some marketplace entries may carry a publisher verification label. That is not a blanket security guarantee.

## Verified upstream references

### Superpowers — Claude Code

Upstream README documents:

```text
/plugin install superpowers@claude-plugins-official
```

It also documents a Gemini CLI extension installation path. See the upstream README for current instructions.

### Matt Pocock Skills — Claude Code

Upstream README documents:

```powershell
claude plugin install mattpocock-skills@claude-plugins-official
```

The upstream README also documents Gemini CLI and other client installation paths.

### Chrome DevTools MCP plugin

The upstream project documents host-specific plugin installation for supported hosts. It bundles skills and a browser debugging integration. Review its permissions and browser-profile behavior before installing. See its README: https://github.com/ChromeDevTools/chrome-devtools-mcp

## Host distinction

- Claude Code plugins use Claude Code marketplaces and plugin commands.
- Cline has its own extension, skill, and MCP configuration surfaces.
- Gemini CLI has its own extensions and Agent Skills support.
- Codex has its own plugin and skill mechanisms.
- OpenCode, Cursor, and VS Code integrations each have host-specific configuration and capabilities.

Do not copy a plugin manifest from one host into another and claim compatibility. Prefer portable Agent Skills for instructions and separate host adapters for native features.

## Selection policy

Do not install every candidate. Add a plugin only when:
- a current project needs its capability;
- the publisher and permissions have been reviewed;
- the license and terms are understood;
- it works with the current host/version;
- it does not duplicate an existing tool without a clear benefit.

No plugin is automatically installed by this toolkit.
