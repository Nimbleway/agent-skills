<p align="center">
  <a href="https://nimbleway.com">
    <img src="assets/nimble-logo.png" width="120" alt="Nimble">
  </a>
</p>

<h1 align="center">Nimble Web Search Skills &amp; Plugin</h1>
<h3 align="center">Live web data for any AI agent, in one plugin</h3>

<div align="center">

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Version](https://img.shields.io/badge/version-1.11.0-green)](https://github.com/Nimbleway/agent-skills)
[![GitHub stars](https://img.shields.io/github/stars/Nimbleway/agent-skills?style=flat)](https://github.com/Nimbleway/agent-skills/stargazers)

</div>

<p align="center">
  ⭐ <em>If these skills save you time, star the repo so more developers can find it.</em>
</p>

<!-- Comparison video (agent with vs. without Nimble) goes here once one exists. -->

Unlock the web for your AI agents: search, scrape, extract structured data, and run business intelligence workflows, all powered by Nimble's web data infrastructure. One plugin for Claude Code, Cursor, and any platform that supports the [Agent Skills spec](https://agentskills.io/specification.md).

**Agent credential protocol:** see [AUTH.md](AUTH.md), the file agents read to authenticate to the Nimble API. Served live at https://nimbleway.com/auth.md.

## Skills

| Category | Skills | What you get |
| -------- | ------ | ------------ |
| **Business Research** | [competitor-intel](skills/competitor-intel/) · [company-deep-dive](skills/company-deep-dive/) · [market-finder](skills/market-finder/) · [monitor-supply-chain-risks](skills/monitor-supply-chain-risks/) | Competitor monitoring, 360° company research, market discovery, and news events that could disrupt a supplier, material, port or route. Find all businesses of a given type in any geography with multi-source verification |
| **Legal use cases** | [search-case-law](skills/search-case-law/) · [search-prior-art](skills/search-prior-art/) · [check-trademark-conflicts](skills/check-trademark-conflicts/) · [track-regulatory-changes](skills/track-regulatory-changes/) | Case law research, prior art search, trademark conflicts, regulatory changes. |
| **Healthcare use cases** | [track-clinical-trials](skills/track-clinical-trials/) · [review-medical-literature](skills/review-medical-literature/) · [track-drug-approvals](skills/track-drug-approvals/) · [compare-hospital-quality](skills/compare-hospital-quality/) | Clinical trial tracking, medical literature review, drug approval tracking, hospital quality comparison. |
| **Insurance use cases** | [research-underwriting-risk](skills/research-underwriting-risk/) · [price-claim-replacements](skills/price-claim-replacements/) · [assess-property-hazards](skills/assess-property-hazards/) | Commercial underwriting research, claim replacement pricing, property hazard research. |
| **Real estate use cases** | [find-rental-comps](skills/find-rental-comps/) · [research-neighborhoods](skills/research-neighborhoods/) · [track-development-projects](skills/track-development-projects/) | Rental comps, neighborhood research, development project tracking. |
| **Recruiting use cases** | [map-talent-pools](skills/map-talent-pools/) · [benchmark-salaries](skills/benchmark-salaries/) · [track-competitor-hiring](skills/track-competitor-hiring/) | Talent market mapping, salary benchmarking, competitor hiring trends. |
| **Public sector use cases** | [find-government-contracts](skills/find-government-contracts/) · [find-grants](skills/find-grants/) · [track-legislation](skills/track-legislation/) | Government contract search, grant search, legislation tracking. |
| **Travel use cases** | [compare-hotels](skills/compare-hotels/) · [find-local-events](skills/find-local-events/) · [check-travel-requirements](skills/check-travel-requirements/) | Hotel comparison, local event discovery, travel requirement checks. |
| **Media use cases** | [monitor-news](skills/monitor-news/) · [fact-check-claims](skills/fact-check-claims/) · [find-statistics](skills/find-statistics/) · [find-podcast-guests](skills/find-podcast-guests/) | News monitoring, fact-checking, statistics research, podcast guest research. |
| **Supply chain use cases** | [vet-suppliers](skills/vet-suppliers/) · [track-commodity-prices](skills/track-commodity-prices/) | Supplier vetting, commodity price tracking. |
| **Market analysis use cases** | [track-competitors](skills/track-competitors/) · [size-a-market](skills/size-a-market/) | Competitor tracking, market sizing. |
| **Ecommerce use cases** | [find-coupon-codes](skills/find-coupon-codes/) · [check-car-value](skills/check-car-value/) · [compare-electronics-prices](skills/compare-electronics-prices/) | Promo codes for a store, used car values, electronics price comparison. |
| **Social listening use cases** | [monitor-brand-mentions](skills/monitor-brand-mentions/) | Recent mentions of a brand across news, blogs, forums, reviews and videos. |
| **Marketing** | [competitor-positioning](skills/competitor-positioning/) · [brand-mention-monitor](skills/brand-mention-monitor/) · [launch-monitor](skills/launch-monitor/) | Track how competitors position themselves: messaging shifts, pricing changes, content gaps, battlecard inputs |
| **Web Research Kit for GTM** | [onboard-your-gtm-agent](skills/onboard-your-gtm-agent/) · [account-fast-search](skills/account-fast-search/) · [account-deep-research](skills/account-deep-research/) · [account-lists-and-enrichment](skills/account-lists-and-enrichment/) · [people-research](skills/people-research/) · [gtm-data-at-scale](skills/gtm-data-at-scale/) | Fast cited lookups, deep account and people research with bundled Web Search Agent specs, ICP lists and CRM enrichment, and GTM datasets at scale with Extract Templates. Formerly the `nimble-for-gtm-research` repo |
| **Web Research Kit for Hedge Funds** | [onboard-your-agent](skills/onboard-your-agent/) · [company-fast-search](skills/company-fast-search/) · [company-deep-research](skills/company-deep-research/) · [filings-media-pdfs](skills/filings-media-pdfs/) · [alt-data-at-scale](skills/alt-data-at-scale/) | Company research for hedge fund and investment teams: fast cited lookups, deep research with 13 bundled hf-* agent specs, filings and PDF parsing, and alternative data at scale. Formerly the `nimble-for-company-investment-research` repo |
| **SEO** | [seo-intel](skills/seo-intel/) | All-in-one SEO intelligence: keyword research, rank tracking, technical site audits with JS rendering, content gap analysis, competitor on-page teardowns, AI visibility across 5 platforms, and GitHub repo SEO. Single entry point with intent-based routing |
| **Productivity** | [meeting-prep](skills/meeting-prep/) · [local-places](skills/local-places/) | Walk into any meeting fully briefed: attendee backgrounds, company context, talking points, relationship mapping. Discover and score local businesses in any neighborhood with interactive maps |
| **Healthcare** | [healthcare-providers-extract](skills/healthcare-providers-extract/) · [enrich](skills/healthcare-providers-enrich/) · [verify](skills/healthcare-providers-verify/) | Extract structured practitioner data from practice websites, enrich provider lists with missing fields, and verify credentials against the NPI registry |
| **Human Resources** | [talent-sourcing](skills/talent-sourcing/) | Source and shortlist candidates from live web data. More skills (comp analysis, interview prep, onboarding) planned |
| **Web Data Toolkit** | [nimble-web-expert](skills/nimble-web-expert/) | Search, scrape, extract, map, and crawl any website. Run site-specific Extract Templates for clean structured data, and Web Search Agents for open-ended research with citations |
| **Data Platforms** | [nimble-databricks-data-products](skills/nimble-databricks-data-products/) | Turn live web data into Databricks data products: discover Nimble Extract Templates, scrape into Delta tables, and build an AI/BI dashboard and/or a deployed Databricks App |

**Business Research**, **Marketing**, **Productivity**, and **Healthcare** skills are one-command workflows. They spawn parallel sub-agents, gather live web data via Nimble APIs, synthesize findings, and deliver structured reports with dates and source URLs. They learn from previous runs and only surface what's new.

Every skill lives directly under `skills/`. The category above is recorded as `metadata.category` in each skill's `SKILL.md` frontmatter. The plugin platforms require a flat skills tree, so categories are metadata rather than folders. See [.claude/CLAUDE.md](.claude/CLAUDE.md#skills-must-stay-flat).

**Web Data Toolkit** skills expose Nimble's raw capabilities for any web task and power the business skills under the hood: search and extract for raw data, Extract Templates for reusable site-specific scraping, and Web Search Agents for open-ended research, enrichment, and dataset building.

## Quick Start

### 1. Install

Install the Nimble CLI (https://docs.nimbleway.com/nimble-sdk/sdks/cli), then sign in:

```bash
nimble login
```

CLI 1.4.0+ signs in with `nimble login`; the API-key method on the linked page still works.

[Sign up](https://online.nimbleway.com/signup) first if you don't have an account.

Then add the skills to your agent:

| Agent | Command |
| ----- | ------- |
| Claude Code, Claude Cowork, claude.ai | `/plugin install nimble` |
| Cursor | `/add-plugin nimble` |
| ChatGPT, Codex app | Open the **Plugins** tab and install [Nimble](https://chatgpt.com/plugins/plugin_asdk_app_6a79de2b746881918127ddf42127ddc4) |
| Codex CLI | `/plugins`, install **Nimble**, then start a new session |
| Other MCP clients, skills CLI | See [more install options](#more-install-options) |

### 2. Try it

Ask in plain language. The matching skill picks it up.

| Ask your agent | Skill | What you get |
| -------------- | ----- | ------------ |
| "Tell me about acme.com" | [company-deep-dive](skills/company-deep-dive/) | A sourced 360° report: funding, leadership, product, and recent news, each with a date and a link |
| "Prepare me for my meeting with Jane from Acme Corp" | [meeting-prep](skills/meeting-prep/) | Attendee backgrounds, company context, and talking points |
| "What are my competitors doing this week?" | [competitor-intel](skills/competitor-intel/) | Launches, hiring, and funding signals. The first run asks who your competitors are |
| "Find all coffee shops in Williamsburg, Brooklyn" | [local-places](skills/local-places/) | A ranked list with reviews, social presence, and an interactive map |
| "Scrape the pricing page at example.com" | [nimble-web-expert](skills/nimble-web-expert/) | Structured data from any page, ready to use |

Prefer the terminal? The CLI works on its own:

```bash
nimble search --query "AI agent frameworks" --max-results 10
```

## More install options

**Claude plugin details.** The plugin's `.mcp.json` auto-registers as a Connector pointing at the Nimble MCP server over native HTTP with OAuth, so there's no API key header to manage. Search and Extract work right after install, without signing in; sign in for free for every other tool. Signed in before? Run `/mcp`, select `plugin:nimble:nimble`, choose Authenticate. In Codex, run `codex mcp login nimble`.

In claude.ai / Cowork the plugin's server offers no sign-in before the daily free limit. To use Agents, Extract Templates, Map or Crawl there, add the Nimble connector at `https://mcp.nimbleway.com/mcp` under `Customize → Connectors`, click **Connect** and complete the browser login (you can create a Nimble account inline if you don't have one).

**Cursor from a clone.** Clone the repo and open it in Cursor. The plugin system auto-discovers skills from `.cursor-plugin/plugin.json`.

**Manual install (without the plugin):**

```bash
claude mcp add --transport http nimble https://mcp.nimbleway.com/mcp
```

> Restart Claude Code after running this, since MCP servers added mid-session aren't available until the next launch. Then run `/mcp`, select `nimble` and choose **Authenticate** to sign in through your browser. No API key goes on the command line.

**skills CLI:** follow the [skills CLI install instructions](https://skills.sh) and add the `Nimbleway/agent-skills` repository. It can install every skill or a single one, such as `competitor-intel`.

## How It Works

Nimble Web Search Skills follow a shared pattern: **preflight** (check CLI, load profile) → **parallel research** (spawn sub-agents for concurrent data gathering) → **analysis** (synthesize findings, deduplicate against previous runs) → **report** (structured output with sources) → **distribute** (offer Notion/Slack delivery).

Core skills expose the Nimble CLI directly: search, extract, map, crawl, run Extract Templates, and run Web Search Agents.

### Local Web Knowledge Wiki

Skills maintain a local web knowledge wiki at `~/.nimble/memory/`: live web intelligence that compounds across sessions, so your agent never starts from scratch. Inspired by [Karpathy's LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f): an AI-maintained, human-owned knowledge base that gets smarter with every run.

- **Local-first indexes:** per-directory entity catalogs for instant lookup, no vector DB needed
- **Obsidian-compatible:** `[[wiki links]]` cross-reference people, companies, and competitors. Open `~/.nimble/memory/` in Obsidian to browse your intelligence graph
- **Cross-entity synthesis:** patterns across competitors, pricing trends, and market signals are surfaced automatically
- **Ad-hoc insights:** say "remember this" mid-conversation and it compounds into the right entity page
- **Activity log:** grep-friendly record of what was learned, when, and by which skill

Every finding carries a verified event date and source URL. Stale signals are dropped, not reported, so your context is always current.

### Platform Compatibility

| Aspect | Claude Code | Cursor | Codex | Grok Build | skills CLI |
| ------ | ----------- | ------ | ----- | ---------- | ---------- |
| Plugin config | `.claude-plugin/` | `.cursor-plugin/` | `.codex-plugin/` | `.grok-plugin/` | N/A (reads `skills/`) |
| MCP config | `.mcp.json` | user's `.cursor/mcp.json` | `.mcp.json` (shared) | inline in manifest | Manual setup |
| Rules | N/A | `rules/*.mdc` | N/A | N/A | N/A |
| Skills | `skills/` (shared) | `skills/` (shared) | `skills/` (shared) | `skills/` (shared) | `skills/` (shared) |

All platforms read the same `skills/` directory. Platform-specific files coexist without interference.

The repository is also an [Agent Plugins v1.0.0](https://agent-plugins.org/) package, the
vendor-neutral format used by VS Code, Cursor, GitHub Copilot, Kiro, and ChatGPT & Codex. Root
`mcp.json` is that format's canonical MCP config. Cursor is listed above as reading the user's own
`.cursor/mcp.json` because that is where a Cursor user pastes the snippet. Cursor does not load
this repository's root `mcp.json`.

### Why there are two MCP config files

`mcp.json` and `.mcp.json` describe the same endpoint in different vocabularies, and no single
file satisfies every consumer:

| Consumer | Transport declared as |
| -------- | --------------------- |
| Root `mcp.json` (Agent Plugins) | `"type": "streamable-http"` |
| `.mcp.json` (Claude Code) | `"type": "http"` |
| Codex | no `type` key; HTTP is inferred from `url` |

The portable schema sets `additionalProperties: false` at the root and on every server, so there
is no room to carry a second vocabulary in one file. `.mcp.json` is the file Claude Code
auto-registers as a Connector, so the two are kept separate deliberately rather than merged.
`python3 scripts/check-plugin-manifests.py` validates both.

Every skill directory is an immediate child of `skills/`, with its vertical recorded as
`metadata.category` in the frontmatter. Reference documents inside a skill's `references/`
directory are named `reference.md`, never `SKILL.md`, which would register them as skills on
platforms that discover recursively. `bash scripts/check-plugin-structure.sh` enforces both
rules, and `python3 scripts/check-plugin-manifests.py` validates the per-platform manifests.

Grok Build is the one platform whose MCP server is declared inline in its manifest rather than by
a path to `.mcp.json`. That keeps `.mcp.json` identical for Claude Code, whose plugin install
auto-registers it as a Connector over native HTTP with OAuth. CI asserts the two declarations
never drift apart.

### CLI Commands

| Command | Description |
| ------- | ----------- |
| `nimble search --query "<q>"` | Real-time web search |
| `nimble extract --url "<url>" --format markdown` | Extract content from a URL |
| `nimble map --url "<url>" --limit 20` | Discover URLs on a site |
| `nimble crawl run --url "<url>" --limit 50` | Crawl a website section |
| `nimble extract:templates list --limit 100` | Browse Extract Templates for known sites |
| `nimble extract:templates run --template <name> --params '{...}'` | Run an Extract Template |
| `nimble agents run --agent-name <name> --input "<task>"` | Start a Web Search Agent run: creates the named agent, or reuses it on repeat calls |
| `nimble agents:runs create --agent-id <id> --input "<task>"` | Start a run against an agent you already hold the ID for |
| `nimble agents:runs get / result --agent-id <id> --run-id <id>` | Poll a run to a terminal state, then fetch its output and citations |

## Contributing

Have a web data workflow that should be one command? We'd love new skills, whether it's sales prospecting, lead enrichment, or anything that turns web data into action. See [CONTRIBUTING.md](CONTRIBUTING.md) for how to build and publish your own.

## Links

- **Nimble**: [nimbleway.com](https://www.nimbleway.com)
- **Documentation**: [docs.nimbleway.com](https://docs.nimbleway.com)
- **Issues**: [github.com/Nimbleway/agent-skills/issues](https://github.com/Nimbleway/agent-skills/issues)
- **Email**: support@nimbleway.com

## License

MIT License. See [LICENSE](LICENSE) for details.

The MIT license covers the code, skills, and documentation in this repository. It does not
grant rights to Nimble's trademarks or brand assets: the Nimble name, the Nimble logo, and
the brand marks under `assets/` remain the property of Nimble and are not licensed for reuse.
