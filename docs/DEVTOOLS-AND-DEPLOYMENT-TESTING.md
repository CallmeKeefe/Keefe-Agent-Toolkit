# Browser DevTools and Deployment Testing

## Choose the right tool

| Tool | Best use | Access boundary |
|---|---|---|
| Playwright CLI | Token-efficient coding-agent browser flows, screenshots, traces, skill-assisted testing | Runs where the CLI and browser are installed; can attach to an explicitly approved browser |
| Playwright MCP | Stateful browser exploration, interaction, network/storage testing, viewport emulation | Only the browser session and capabilities configured for the MCP server |
| Chrome DevTools MCP | Computed CSS, DOM, console, network, performance traces, screenshots | Exposes inspected browser page data to the connected agent |
| Vercel MCP | Project/deployment discovery, deployment details, logs, runtime errors, URL fetching | Requires OAuth authorization and access to the correct Vercel team/project |
| Supabase MCP | Schema, migrations, logs, SQL, advisors, project metadata | Use project scoping, read-only mode, and restricted feature groups where possible |

## Local server access is separate from hosted deployment access

A hosted deployment MCP does not automatically reach localhost or the developer's filesystem. To test a local app, the agent needs authorized local terminal access, the project directory, the ability to start the documented dev server, and a browser tool configured to reach that local port. Keep the server bound to localhost unless external access is intentionally required. Never expose a development server to the public internet just to make an agent test it.

For Claude Code, verify actual access rather than assuming it:
- inspect enabled tools, permissions, project trust, and MCP connection status;
- run the project's documented test command;
- start the local server and verify its health/readiness;
- open the exact localhost URL in the configured Playwright/DevTools browser;
- capture console, network, screenshot, and trace evidence.

## Suggested setup references

### Playwright MCP
Official guide: https://playwright.dev/docs/getting-started-mcp

    claude mcp add playwright npx @playwright/mcp@latest

Enable optional capabilities only when needed, such as network, storage, devtools, or testing. Review current CLI help before changing configuration.

### Playwright CLI
Official coding-agent guide: https://playwright.dev/docs/getting-started-cli

    npm install -g @playwright/cli@latest
    playwright-cli install --skills --global

The CLI is designed for coding-agent loops and can attach to a local browser through an explicitly configured CDP endpoint or extension.

### Chrome DevTools MCP
Upstream: https://github.com/ChromeDevTools/chrome-devtools-mcp

    claude mcp add chrome-devtools npx -y chrome-devtools-mcp@latest

Use a dedicated Chrome profile. Review upstream privacy guidance and disable optional usage statistics if desired. Its browser access can expose page content and DevTools data.

### Vercel MCP
Official guide: https://vercel.com/docs/agent-resources/vercel-mcp

    npx -y add-mcp https://mcp.vercel.com -g

Complete OAuth in the browser and authorize the intended team. Inspect project and deployment access before using write-capable operations. Vercel MCP and Vercel CLI authentication are separate.

### Supabase MCP
Official guide: https://supabase.com/docs/guides/ai-tools/mcp

Prefer a dedicated development project, project scoping, read-only mode, and limited feature groups. Keep approval controls for SQL writes, migrations, and resource changes.

## Verification checklist

- [ ] Exact repository, branch, commit SHA, and environment identified.
- [ ] Local server readiness confirmed or exact deployment URL inspected.
- [ ] Browser/tool version and viewport recorded.
- [ ] Critical user journeys tested with synthetic data.
- [ ] Console errors and failed network requests inspected.
- [ ] Computed CSS and responsive overflow checked for visual bugs.
- [ ] Screenshots/traces retained as evidence.
- [ ] Backend integration tests run against isolated services.
- [ ] No production mutation or destructive action performed without approval.
- [ ] Untested environments and remaining risks reported.

A passing build is not browser QA. A preview deployment is not production verification. A tool being listed in a catalog is not proof that the user's Claude Code installation is connected to it.
