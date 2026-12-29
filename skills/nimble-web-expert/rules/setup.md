---
description: One-time setup instructions for Nimble — plugin install (Claude products), CLI install (terminal agents), or manual MCP config (Cursor/VS Code). Load this only when the quick check in SKILL.md fails.
alwaysApply: false
---

# Nimble Setup

Pick the path that matches your host:

| Host | Best path |
|---|---|
| Any Claude product (Claude Code, Claude Cowork, claude.ai) | **Plugin install** — `/plugin install nimble`. Auto-registers MCP as a Connector. OAuth handles auth. **§1 below.** |
| Codex CLI / other terminal-only agents | **CLI install** — the user installs it from https://docs.nimbleway.com/nimble-sdk/sdks/cli, then runs `nimble login`. **§2 below.** |
| Cursor / VS Code / other MCP clients | **Manual `mcp.json`** snippet. **§3 below.** |

---

## 1. Plugin install (Claude products — recommended)

```
/plugin install nimble
```

The Nimble plugin includes a `.mcp.json` that auto-registers as a Connector
pointing at `https://mcp.nimbleway.com/free` over native HTTP with OAuth. After
install, Search and Extract work without signing in, up to a daily free limit. To
use every tool, sign in for free: run `/mcp`, select the Nimble server
(`plugin:nimble:nimble`) and choose **Authenticate** — no API key needed.

In claude.ai / Claude Cowork, the connector appears under
`Customize → Connectors` as **Nimble** — click **Connect** and complete the
browser login to activate it (see the not-connected section below).

Verify:

```bash
claude mcp list | grep nimble
```

Expect: `plugin:nimble:nimble: https://mcp.nimbleway.com/free (HTTP) - ✓ Connected`.
Signed out, the server lists only `nimble_search` and `nimble_extract`; after
signing in it lists every tool.

### Plugin installed but connector not connected (Cowork / claude.ai)

The most common Cowork / claude.ai state: the plugin is installed
(`mcp__plugin_nimble_nimble__*` tools are listed) but its connector isn't
connected, so live data calls fail. Run the call the task needs directly — no
probe. If a listed tool returns an auth/not-connected error, the connector isn't
connected: tell the user this verbatim and wait for their choice. If they prefer
another web tool, use it and say the data didn't come from Nimble:

> Your Nimble plugin is installed, but its connector isn't connected yet — that's
> why I can't fetch live data. To connect it:
>
> 1. Open **Customize → Connectors**
> 2. Find **Nimble** and click **Connect**
> 3. Complete the login in your browser. **No Nimble account?** You can create one
>    right there during login.
> 4. Once it shows **Connected**, re-run your request.
>
> Or tell me to go ahead with another web tool instead.

**If a tool returns an OAuth "Authorize" link instead of data**, present the link
exactly as given and stop. Do **not** invent a completion step ("paste the URL
back", "I'll complete the connection") — no such step exists — and do **not**
claim the tools will activate and then call them in the same turn. Wait for the
user to authorize, then retry the call.

### Signed out on `/free` (only `nimble_search` and `nimble_extract` listed)

Signed out, `/free` lists only Search and Extract, which work up to a daily free
limit (at the limit the first call returns a sign-up notice, then the server asks
the user to sign in). When the task needs Web Search Agents, Extraction
Templates, Crawl or Map and those tools aren't listed, tell the user in one line
and wait — never call an unlisted tool to trigger sign-in.
With no interactive user (`claude -p`, scheduled runs), say the step needs sign-in and continue on Search and Extract instead of waiting.

The sign-in line:

> Sign in to Nimble for free: in Claude Code run `/mcp`, select `plugin:nimble:nimble`, choose **Authenticate**; in Codex run `codex mcp login nimble`; in claude.ai or Cowork, add the Nimble connector at `https://mcp.nimbleway.com/mcp` (Customize → Connectors) to use Agents, Extract Templates, Map or Crawl.

At the daily free limit, Search or Extract returns the server's own notice once:
relay it as given, including its sign-up link, and don't add a second sign-in
line. A sign-in request after that means the connector is connected: give the
line above, not the connector steps. After sign-in every tool is listed;
continue the task.

---

## 2. CLI install (Codex / terminal-only environments)

### One-time init (run once per machine)

Check that the CLI is installed and signed in:

```bash
nimble --version || echo "nimble CLI: MISSING — see Install nimble CLI below"
nimble whoami || echo "Not signed in — see Sign in below"
```

If `nimble` is not found, have the user install it first (below), then re-run the check.

---

## Install nimble CLI

Ask the user to install it themselves from https://docs.nimbleway.com/nimble-sdk/sdks/cli. Don't run the install yourself. Then re-run the check above.

---

## Sign in

Ask the user to run `nimble login` in their own terminal and choose the browser option. On a machine with no browser, they choose **Paste an API key** at the same prompt instead, which keeps the key in their terminal. The CLI stores the sign-in itself, so no key is copied, pasted or exported. Never ask for an API key in the chat, never read or print one, and never edit the user's profile or settings files on their behalf.

After the user signs in, re-run the check above, then run `nimble ...` directly.

---

## 3. Manual `mcp.json` (Cursor / VS Code / other MCP clients)

Paste into the host's MCP settings (e.g., `.cursor/mcp.json`):

```json
{
  "mcpServers": {
    "nimble": {
      "type": "http",
      "url": "https://mcp.nimbleway.com/mcp"
    }
  }
}
```

First tool call triggers OAuth in your browser. If the host doesn't speak
native HTTP MCP yet, point the user to the host's own docs for connecting a
remote MCP server, or to a stdio bridge such as
[mcp-remote](https://www.npmjs.com/package/mcp-remote), and give them the
server URL `https://mcp.nimbleway.com/mcp`.

---

## Nimble Docs MCP (optional but recommended)

Gives Claude instant access to the full Nimble documentation — CLI flags, Extract Template and Web Search Agent schemas, API reference.

**Add with one command:**

```bash
claude mcp add --transport http nimble-docs https://docs.nimbleway.com/mcp
```

Restart Claude Code to activate.

**If the docs MCP isn't connected:** use the CLI's built-in help (`nimble --help`,
`nimble <command> --help`) and the rules bundled with this skill. Don't download docs pages
to follow at run time.
