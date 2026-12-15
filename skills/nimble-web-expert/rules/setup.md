---
description: One-time setup instructions for Nimble — plugin install (Claude products), CLI install (terminal agents), or manual MCP config (Cursor/VS Code). Load this only when the quick check in SKILL.md fails.
alwaysApply: false
---

# Nimble Setup

Pick the path that matches your host:

| Host | Best path |
|---|---|
| Any Claude product (Claude Code, Claude Cowork, claude.ai) | **Plugin install** — `/plugin install nimble`. Auto-registers MCP as a Connector. OAuth handles auth. **§1 below.** |
| Codex CLI / other terminal-only agents | **CLI install** — `npm i -g @nimble-way/nimble-cli` + API key. **§2 below.** |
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
connected: tell the user this verbatim and **stop** — never fall back to
WebFetch, WebSearch, curl, or any other tool:

> Your Nimble plugin is installed, but its connector isn't connected yet — that's
> why I can't fetch live data. To connect it:
>
> 1. Open **Customize → Connectors**
> 2. Find **Nimble** and click **Connect**
> 3. Complete the login in your browser. **No Nimble account?** You can create one
>    right there during login.
> 4. Once it shows **Connected**, re-run your request.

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

Check that the CLI is installed and the key is available:

```bash
nimble --version || echo "nimble CLI: MISSING — see Install nimble CLI below"
if [ -n "$NIMBLE_API_KEY" ]; then echo "NIMBLE_API_KEY: set"; else echo "NIMBLE_API_KEY: MISSING — see Set up API key below"; fi
```

If `nimble` is not found, install it first (below), then re-run the check.

---

## Install nimble CLI

```bash
npm i -g @nimble-way/nimble-cli
```

Then re-run the check above.

---

## Set up API key

**Step 1 — Open the Nimble dashboard:**

```bash
open -a "Google Chrome" "https://online.nimbleway.com/overview" 2>/dev/null || open "https://online.nimbleway.com/overview"
```

Go to **Overview → API Token** and copy your token. Don't paste it into the chat.

**Step 2 — The user adds it to their own environment:**

Tell the user to add `export NIMBLE_API_KEY="YOUR_API_KEY"` (with their token in place of `YOUR_API_KEY`) to their shell profile (`~/.zshrc` or `~/.bashrc`), then quit the agent and start it again from a new terminal, so it inherits the key. This works for Codex, Claude Code and other terminal agents. In Claude Code only, setting it under `env` in `~/.claude/settings.json` and restarting Claude Code also works. Each shell command runs in its own process, so an `export` run by the agent doesn't reach later commands. Never edit the user's profile or Claude's settings files on their behalf, and never prepend `export NIMBLE_API_KEY=...` to a command.

After the restart, re-run the check above, then run `nimble ...` directly.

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

**Fallback — extract docs directly if MCP is unavailable:**

```bash
# Compact overview
nimble --transform "data.markdown" extract \
  --url "https://docs.nimbleway.com/llms.txt" --format markdown

# Full documentation
nimble --transform "data.markdown" extract \
  --url "https://docs.nimbleway.com/llms-full.txt" --format markdown > .nimble/nimble-docs-full.md
head -200 .nimble/nimble-docs-full.md
```

If bash is also unavailable, use `WebFetch` on `https://docs.nimbleway.com/llms.txt`.
