# Plugin Catalog

Plugins are host-specific packages. A Claude Code plugin does not automatically install in Cline or Gemini CLI. The links below are upstream entry points, not bundled copies.

## Candidate integrations

| Project / plugin | Purpose | Source |
|---|---|---|
| Superpowers | Structured brainstorming, planning, TDD, debugging, review | https://github.com/obra/superpowers |
| Matt Pocock Skills | Engineering and productivity skill collection | https://github.com/mattpocock/skills |
| Figma | Design context and design-to-code workflows | https://claude.com/marketplace/plugins |
| Vercel | Hosting and deployment context | https://claude.com/marketplace/plugins |
| Cloudflare | Cloudflare product and infrastructure workflows | https://claude.com/marketplace/plugins |
| Supabase | Database and backend management, only if a project needs it | https://claude.com/marketplace/plugins |
| Atlassian | Jira/Confluence workflows, only if the account uses Atlassian | https://claude.com/marketplace/plugins |

Anthropic's Marketplace currently labels some entries “Anthropic verified”. That is a marketplace status, not a blanket security guarantee.

## Verified installation references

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

## Selection policy

Do not install every candidate. Add a plugin only when:
- a current project needs its capability;
- the publisher and permissions have been reviewed;
- the license and terms are understood;
- it works with the current host/version;
- it does not duplicate an existing tool without a clear benefit.

No plugin is automatically installed by this toolkit.
