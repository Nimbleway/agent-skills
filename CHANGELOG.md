# Changelog

## [Unreleased]

### Added
- **`monitor-supply-chain-risks` use-case skill** for the Nimble gallery agent template `monitor-supply-chain-risks`: the recent news events that could disrupt a supplier, material, region, port or shipping route, each with its date, place, kind of risk, effect and status, every value with its source and a confidence grade.
- **30 use-case skills** for the Nimble gallery agent templates of the same names, every value with its source and a confidence grade:
  - Legal: `search-case-law`, `search-prior-art`, `check-trademark-conflicts`, `track-regulatory-changes`.
  - Healthcare: `track-clinical-trials`, `review-medical-literature`, `track-drug-approvals`, `compare-hospital-quality`.
  - Insurance: `research-underwriting-risk`, `price-claim-replacements`, `assess-property-hazards`.
  - Real estate: `find-rental-comps`, `research-neighborhoods`, `track-development-projects`.
  - Recruiting: `map-talent-pools`, `benchmark-salaries`, `track-competitor-hiring`.
  - Public sector: `find-government-contracts`, `find-grants`, `track-legislation`.
  - Travel: `compare-hotels`, `find-local-events`, `check-travel-requirements`.
  - Media: `monitor-news`, `fact-check-claims`, `find-statistics`.
  - Supply chain: `vet-suppliers`, `track-commodity-prices`.
  - Market analysis: `track-competitors`, `size-a-market`.
- **5 more use-case skills** for the Nimble gallery agent templates of the same names, every value with its source and a confidence grade:
  - Ecommerce: `find-coupon-codes`, `check-car-value`, `compare-electronics-prices`.
  - Media: `find-podcast-guests`.
  - Social listening: `monitor-brand-mentions`. `brand-mention-monitor` stays the recurring, scored social-listening sweep.
- **Plugin icon** in `.claude-plugin/` (1024×1024): the Nimble mark from the brand SVG on Nimble yellow, matching the logo in `assets/`, and declared with the `icon` field in `plugin.json`, which is where the Claude plugin directory reads it. The directory needs a 512–2048 px square icon.

### Security
- **Skills no longer read the API key from the environment.** The `curl` REST examples in `alt-data-at-scale`, `gtm-data-at-scale`, `filings-media-pdfs`, `account-deep-research`, `company-deep-research` and `account-lists-and-enrichment` now run the same requests through the `nimble` CLI (the request body goes in as JSON on stdin). Sign-in is the CLI's browser OAuth (`nimble login`) or the MCP server's, and every key check is `nimble whoami`, which never prints the key. `AUTH.md`, the README, `.claude/CLAUDE.md`, the shared playbook and onboarding, `nimble-web-expert` and the onboarding skills follow the same flow; SDK examples use a `YOUR_API_KEY` placeholder; the unused root `.env.example` is removed. Realtime Media downloads to a local file are left to the user's own SDK code, since the CLI can't save raw bytes.
- **No Nimble CLI install commands in the plugin.** Skills, the playbook and docs ask the user to install the CLI from its docs page instead of showing or running a global package install.
- **No other download-and-run steps.** `nimble-web-expert` browser investigation, the `seo-intel` GitHub audit and the Databricks integration setup link each tool's own install or setup page instead of showing package-manager installs or a clone-and-run of the cookbook's deploy script.
- **`nimble-databricks-data-products` ships no image file.** The "Powered by Nimble" badge draws the yellow "N" tile in markup, so the skill no longer bundles the logo or copies it into the user's app.
- **`filings-media-pdfs` keeps parse warnings.** The parse example saves the response once and reads both the markdown and `warnings` from it, instead of piping straight to the markdown and losing them.
- **Onboarding probe tables cover the CLI.** `onboard-your-agent` and `onboard-your-gtm-agent` say what to do when `nimble whoami` prints `Not authenticated` or the CLI is older than 1.4.0.
- **README notes `nimble login`** needs CLI 1.4.0+, since the linked CLI page still describes only the API-key method.
- **Skill API calls carry `--client-source nimble-agent-skills`**, so Nimble can attribute them to this plugin; `nimble whoami`, `nimble login` and `nimble --version` stay untagged since they make no API call.
- **`people-research` says where to read the two shared agents' input format** (the gallery template's `suggested_questions`), since their specs are not in this skill.
- **Sign-in on a machine with no browser**: `nimble-web-expert` setup and the shared onboarding say to choose **Paste an API key** at the `nimble login` prompt, which keeps the key in the user's terminal.
- **`people-research` creates four of its agents from bundled specs.** `people-discovery`, `person-brief`, `buying-committee-map` and `contact-job-change-monitor` are not in the public gallery, so the skill no longer says all six are; it creates those four from the specs it already ships.
- **Use-case skills ask for a CLI update below 1.4.0.** All 41 now check the version before `nimble whoami`, since 1.2 and 1.3 have no `nimble login`, and the 30 newest tag `nimble agents list` with `--client-source`.
- **Single async runs and template refine, edit and delete use the CLI** in `alt-data-at-scale` and `gtm-data-at-scale`, not raw endpoints that needed the API key.
- **The structure check fails when an agent spec shipped in two skills differs**, so the six specs in `account-lists-and-enrichment` and `account-deep-research` stay in step.
- **Skills no longer forbid other web tools.** Nimble stays the default. When it isn't connected, the skills still stop and show how to connect it. If the user asks for another tool, `nimble-web-expert` names it in the source line. `nimble-web-expert` no longer calls itself the only way to reach live websites.
- **The directory check also fails on** skill text that names or rules out Claude's other web tools, or claims to be the only way to reach the web.
- **No runner or install commands in skills and docs.** The `nimble-web-expert` batch scripts run with plain `python3` (3.9+), and the onboarding skills link to Claude Code's plugin instructions instead of a one-line install command.
- **No script or code sample touches a bundled image.** The onboarding chart generator no longer takes the screenshot, and image paths are Markdown images or links instead of inline code.
- **The directory check also fails on** package runners and install commands in skills, docs and skill scripts, and on bundled images named in inline code, a code block or a script. The structure check warns when an onboarding page changes without its screenshot.
- **The directory check catches more shapes**: `<script src>` with spaces or split across lines, `fetch` with spaces or backticks, dynamic `import()` of a URL; more package-manager install pre-approvals and broad `pnpm`, `yarn` and `bun` entries; and "read", "load", "fetch" or "consult" a URL in any case.
- **Async polling uses the CLI.** `alt-data-at-scale`, `gtm-data-at-scale`, `filings-media-pdfs`, `account-lists-and-enrichment`, `account-deep-research`, `company-deep-research` and `people-research` start and poll tasks, batches, agent runs and job runs with `nimble agents run`, `nimble tasks get/results`, `nimble batches progress/get`, `nimble agents:runs get/result` and `nimble jobs:runs get` instead of bare REST paths that needed the API key.
- **`account-lists-and-enrichment` ships its six agent specs** in its own `agents/` folder. `gtm-icp-discovery` and `gtm-account-enrichment` are not in the public gallery, so installed alone the skill could not create them; the table no longer says all six are in the gallery.
- **Skill preflights check `nimble whoami`, not the API key.** The Step 0 lines in ten skills and seven `seo-intel` workflows that stopped on "API key unset" now stop when the CLI is missing, below 1.4.0, or `nimble whoami` fails, so users signed in with `nimble login` get through. The directory check fails on an "API key unset" gate.
- **The minimum Nimble CLI is now 1.4.0**, the first version with `nimble login` and `nimble whoami`, which the skills now use to check sign-in. On 1.2.0 and 1.3.0 `nimble whoami` fails, so the skills took a signed-in user as signed out and sent them to a `nimble login` command that did not exist. The skills evals install CLI 1.5.0 instead of 1.2.0.
- **`brand-mention-monitor` reports load nothing from the web.** The geographic map is drawn in plain SVG (a lat/lng grid with the hotspots) instead of d3, topojson and world-atlas data from cdnjs, jsDelivr and unpkg, so every generated report is self-contained. The skill's own description of the map no longer says it loads from world-atlas on a CDN, and the directory check fails on a skill naming a CDN. The unused `example.html` sample report is removed.
- **The directory check also fails on** reading `NIMBLE_API_KEY` from the environment (`$NIMBLE_API_KEY`, `os.environ`, `getenv`) on a shown Nimble CLI install command, and on skill HTML templates that load a script or data from the web, across skills, `_shared/`, agents, `AUTH.md`, the README and `.claude/`.
- **Skills no longer download or follow instructions at run time.** The ten use-case skills (`account-brief`, `account-discovery`, `account-enrichment`, `account-signals`, `credit-risk`, `deal-sourcing`, `decision-maker-identification`, `due-diligence`, `kyc-screening`, `portfolio-monitoring`) stop pre-approving the CLI's global install and `WebFetch`, and carry their CLI setup steps instead of following the hosted onboarding page. `nimble-web-expert` uses the CLI's own help instead of downloading `llms.txt`. `people-research` and `account-lists-and-enrichment` take agent specs from the Nimble gallery instead of GitHub `main`. The onboarding skills link the docs for the user only.
- **The directory check also fails on** pre-approved `WebFetch` or install commands and on instructions or specs read from the web at run time.
- **Skills no longer tell Claude to skip permission prompts.** The shared playbook, `CLAUDE.md`, and every skill and `seo-intel` workflow that spawned sub-agents with a bypass permission mode now spawn them with the default mode, so the user still approves each tool call. This was flagged by the Claude plugin directory security scan.
- **Broad command pre-approvals removed from `allowed-tools`.** `Bash(python3:*)`, `Bash(bash:*)`, `Bash(npm:*)`, `Bash(uv:*)`, `Bash(claude:*)`, `Bash(export:*)`, `Bash(open:*)`, `Bash(gh:*)` and `Bash(databricks:*)` are gone; these commands now ask before running. `nimble-web-expert` and `launch-monitor` pre-approve only `Bash(claude mcp list)` for the connection check.
- **`nimble-web-expert` setup no longer writes `~/.claude/settings.json`.** It checks the CLI and its sign-in separately, and has the user sign in with `nimble login`, instead of the agent exporting or saving a key.
- **`plugin.json` links Nimble's privacy policy** (`privacyPolicyUrl`), which the directory requires for a plugin with a remote MCP server.
- **`Skill` and `Task` removed from `allowed-tools`** in `nimble-web-expert` and `nimble-databricks-data-products`; they pre-approved running any skill or sub-agent.
- **No download-and-run commands.** `setup.md` no longer ships a config that launches an unpinned `mcp-remote` package, and the README and onboarding skills link to the skills CLI's own install instructions instead of showing its command.
- **The README's manual MCP install uses browser sign-in** (`claude mcp add` then `/mcp` → Authenticate) instead of an API-key header, so no key is typed on the command line or left in shell history.
- **Sub-agent fallback respects declined commands.** When a sub-agent returns nothing, the main context still runs those searches, except a command the user explicitly declined, which is reported as skipped. With no interactive user (`claude -p`, scheduled runs), skills run searches from the main context instead of spawning sub-agents.
- **No python3 in routine steps.** The preflight's 14-days-ago date uses `date`, and the `last_runs` profile update uses `date` plus the Edit tool, so these steps don't need approval now that `Bash(python3:*)` is gone.
- **Sub-agents report declined commands.** The playbook, `nimble-researcher` and every agent prompt tell sub-agents to add `DECLINED: <command>` after their results, and the fallback skips those commands instead of rerunning them from the main context.
- **`seo-intel` agents that return JSON record declines inside it** as `"error": "declined"` (content-gap, audit, AI-visibility and SEO extraction prompts), and the workflow fallbacks skip those records.
- **Declining a sub-agent launch skips its searches.** The playbook fallback no longer runs a declined agent's searches from the main context.
- **Skill-level fallbacks point to the playbook's declined-command rule** instead of restating it, in `meeting-prep`, `company-deep-dive`, `competitor-positioning`, `local-places` and five `seo-intel` workflows.
- **`seo-intel` rank tracker keeps unchecked keywords out of trends.** Snapshots mark each keyword `checked`, deltas and position counts use keywords checked in both snapshots, and a skipped keyword keeps its last checked position as the next baseline. Snapshots saved before the `checked` field existed count as checked.
- **`Agent` removed from `allowed-tools`** in the 13 skills that spawn sub-agents. Each spawn now asks for approval, like any other tool that isn't pre-approved, and the directory check rejects `Agent` (the current name of `Task`).
- **`seo-intel` workflows don't report unexamined pages as gaps.** The content-gap, keyword-research, rank-tracker, competitor-keywords and site-audit fallbacks rerun pages or keywords an agent returned as errors, and a page that was never examined is treated as unknown rather than missing.
- **New CI check `scripts/check-directory-policy.py`** fails on sub-agents that skip approvals, broad Bash pre-approvals or `Skill`/`Task`/`Agent` entries in `allowed-tools`, a `CLAUDE.md` at the plugin root, or a missing `privacyPolicyUrl`.
- **`.gitignore` ignores `.claude/` folders at any depth**, keeping only the root `.claude/CLAUDE.md` tracked.
- **`CLAUDE.md` moved to `.claude/CLAUDE.md`.** A `CLAUDE.md` at the plugin root isn't loaded for people who install the plugin; Claude Code still loads it from `.claude/` for contributors.

### Changed
- **The product name is now "Extract Template" everywhere**, replacing the earlier "Extraction" form. This covers every skill, `_shared/`, the README, `CLAUDE.md`, `CONTRIBUTING.md`, and every plugin manifest's `description`, `longDescription`, and `keywords`. Evals map the old gold `solution` label onto the new name.
- **Business skills call site-specific scrapers Extract Templates, not WSAs.** `market-finder`, `local-places`, the three `healthcare-providers-*` skills, `competitor-intel`, `competitor-positioning`, `company-deep-dive`, `meeting-prep`, `talent-sourcing`, and the `seo-intel` workflows only ever ran `extract:templates`, yet described those calls as "WSAs", "Web Search Agents", or "agents". "Web Search Agent (WSA)" now refers only to `nimble agents` / `agents:runs`. Command usage is unchanged.
- **Reference files renamed to match their content.** `healthcare-providers-*/references/wsa-reference.md` is now `extract-templates-reference.md`, `local-places/references/wsa-pipeline.md` is now `extract-templates-pipeline.md`, and `nimble-databricks-data-products/references/nimble-agents.md` is now `extract-templates.md`. Every link is updated.
- **`nimble-databricks-data-products` describes its UC functions as operating on Extract Templates.** The functions keep their integration names (`nimble_agent_list`, `nimble_agent_describe`, `nimble_agent_run`). The control-table column stays `agent`, so existing `_queries` tables keep working.
- **`local-places` and `company-deep-dive` point sub-agents at `extract:templates batch`**, replacing the removed `agent run-batch`.
- **`nimble-web-expert` README** lists Extract Templates (`nimble extract:templates`) and Web Search Agents (`nimble agents`) separately, replacing "pre-built agents" and the retired `nimble agent` command.
- **The `alt-data-at-scale` and `gtm-data-at-scale` template catalogs describe each entry as a template.** The descriptions, copied from the templates API, called each Extract Template an "agent".
- **Evals normalize Web Search Agent commands to `nimble agents` / `nimble agents create`**, replacing the retired singular label `nimble agent create`.

## [1.11.0] - 2026-11-25

### Changed
- **Signed in before? Run `/mcp`, select `plugin:nimble:nimble`, choose Authenticate.** The Claude Code, Codex and Grok plugins now connect to `https://mcp.nimbleway.com/free` instead of `/mcp`, and sign-ins are saved per server address, so the server shows Connected but signed out until you sign in once more. Search and Extract are free right after install, without signing in, up to a daily free limit (signed out, the server lists only `nimble_search` and `nimble_extract`). Every other tool (Web Search Agents, Extraction Templates, Crawl, Map) appears after a free sign-in: in Claude Code, `/mcp` → select the Nimble server → **Authenticate**; in Codex, `codex mcp login nimble`. claude.ai and Cowork offer no sign-in on `/free` before the daily free limit: there, add the Nimble connector at `https://mcp.nimbleway.com/mcp` to use Agents, Extract Templates, Map or Crawl. Codex reads the same `.mcp.json` (its manifest's `mcpServers` path), and the Grok manifest declares the same server inline. The portable `mcp.json` (Cursor and other Agent Plugins hosts) is unchanged and still points at `/mcp`.
- **Skills handle the signed-out free tier.** `nimble-web-expert` runs Search/Extract with no `nimble_agents_list` probe; when a task needs a tool that isn't listed, it tells the user in one line to sign in (`/mcp` → **Authenticate**) and never calls an unlisted tool. The ten agent-run use-case skills, the Web Research Kit research skills (`account-deep-research`, `company-deep-research`, `people-research`, `account-lists-and-enrichment`) and the shared playbook treat "`nimble_search` listed, `nimble_agents_list` not" as signed out on the free tier and ask the user to sign in before running Web Search Agents; `gtm-data-at-scale` and `alt-data-at-scale` do the same for Extract Templates, and the fast-search skills fall back to Extract. The two onboarding skills route the request first and ask for sign-in only when the chosen skill needs Web Search Agents or Extract Templates.

### Added
- **Web Research Kit for GTM and Web Research Kit for Hedge Funds moved in.** The six skills from `Nimbleway/nimble-for-gtm-research` (`onboard-your-gtm-agent`, `account-fast-search`, `account-deep-research`, `account-lists-and-enrichment`, `people-research`, `gtm-data-at-scale`) and the five from `Nimbleway/nimble-for-company-investment-research` (`onboard-your-agent`, `company-fast-search`, `company-deep-research`, `filings-media-pdfs`, `alt-data-at-scale`) now live directly under `skills/`, with their bundled agent specs, references and onboarding assets. Each repo's benchmark summary is now `references/benchmark.md` in its onboarding skill, and install commands and spec URLs point at this repo.

## [1.10.0] - 2026-11-10

### Changed
- **The ten use-case skills run once and offer more afterwards.** The flow is now: interview, connect Nimble, run the template at medium effort (or the effort the user asks for), show the result, offer next steps (a high-effort run, another request, a recurring setup). The quick-look step and the medium and high runs started together are gone. The skill announces the run with its expected time for that effort ("Expected to take 1-3 minutes"), and writes one line if the run passes the top of that range. Only transient errors are retried; an empty result is shown with the sources it checked.
- **The interview uses the host's question UI.** The skill opens by acknowledging its role (for example "Sure, I'll use Nimble to be your deal sourcing assistant"), asks the key question first, then the optional ones together (`AskUserQuestion` in Claude Code, ChatGPT's interactive question form). Questions are single-select. Open-ended ones get example options, and every question allows a typed answer: the skill adds an "Other" choice where the host has no free-text choice of its own. A skipped question uses a named default, through the host's own Skip control where it has one (Claude) and otherwise a Skip option labelled with the default. Answers from earlier conversations are not reused, except a stable fact about the user offered as "(from before)".
- **Nimble must be connected before any research is shown.** The skills ask to connect after the interview. They check the connection through the MCP tool and the CLI, and only connect when neither succeeds. They show the host's card to connect or install Nimble (the Connect card in Claude, the install card in ChatGPT), then the authorization link a check returned, then the agent onboarding steps where commands can be run (the API key fallback when only the CLI is available and it has no key), and otherwise tell the user where to click. The onboarding page, which is written for the agent, is never linked to the user. The connection is confirmed with an "I've connected Nimble" option, and nothing from the host's own search or from memory is shown first. The CLI equivalents, tagged with `--client-source nimble-agent-skills`, are listed for the connection check and the agent calls. `WebSearch` and `nimble_search` are removed from the skills' `allowed-tools`.
- **Results are written out in the chat:** a one-line headline, a table or sections in the shape that fits, a source link beside each claim, and a closing line on what a deeper run may find.
- **Inputs follow the templates.** `account-discovery` asks for geography and size separately and adds best-fit examples; `deal-sourcing` asks for sector, geography and ownership separately; `account-brief` adds a meeting goal; `decision-maker-identification` adds a region or business unit; `credit-risk` adds the country of registration; `kyc-screening` adds the website; `portfolio-monitoring` asks for a ticker or domain with each holding.
- **One account, company, holding or entity per run.** The list handling (parallel runs, slices, merging) is removed, and `account-enrichment` no longer asks for a CRM record ID or a CSV.
- **Cleanup.** The descriptions drop the process sentence and the landing-page reference, and the "Using Nimble well" links and the `$ARGUMENTS` line are removed from the ten skills.

## [1.9.0] - 2026-10-26

### Changed
- **The ten use-case skills show results in three steps instead of one long wait.** Step 1 of 3 shows quick search results (not agent runs) in about a minute. The skill starts the template at medium and high effort together as soon as Nimble is connected; step 2 of 3 shows the medium result and step 3 of 3 the high result, each as it arrives, with a progress line at the start of each step. If the high run finishes first, the skill goes straight to step 3.
- **Effort is the user's choice.** The skills no longer leave effort to the template. By default they run medium and high; if the user asks for a specific effort, they run only that one.
- **`nimble_search` added to the skills' `allowed-tools`** for the quick results step.

## [1.8.0] - 2026-10-26

### Added
- **Ten use-case skills, one per Nimble gallery agent template:** `account-discovery`, `account-enrichment`, `decision-maker-identification`, `account-brief`, `account-signals` (go-to-market) and `due-diligence`, `portfolio-monitoring`, `credit-risk`, `kyc-screening`, `deal-sourcing` (finance research). Each skill connects Nimble first without blocking, interviews the user for the template's required and optional inputs, gives a quick first pass from the host's own search, then runs the template of the same name. The agent's instructions, sources and schema live in the template, not in the skill. These skills are the targets of the use-case landing-page prompts and are also served at `docs.nimbleway.com/skills/<name>/SKILL.md`.

## [1.7.0] - 2026-08-24

### Changed
- **`nimble-web-expert` treats an access barrier as an outcome to report, not a tier to climb.** Render-tier escalation is triggered by empty or truncated content and by a page shell that never hydrated. A CAPTCHA, a human-verification page, or a sign-in wall returned in place of the target is reported plainly and stops the run; where a supported alternative exists the skill takes it — `--focus social` search for social profiles, public search results for gated articles. Stated in Core principles, in Guardrails, and in the render-tier section of the `nimble extract` reference.
- **Driver tiers are described by what they do** — fast HTTP, headless browsing, headful browsing, full browser profile — in the `nimble extract` reference. Every driver remains available and the `--driver` values are unchanged.
- **The known-site table in `error-handling.md` gives the supported path for each scenario**, with `--focus social` documented as the route to LinkedIn and X data.
- **Browser `fetch` is documented as a same-session request** to the page's own API endpoints, and network capture as returning structured JSON with no HTML parsing needed.
- **`launch-monitor`'s description covers press, Reddit, LinkedIn, JavaScript-heavy pages, and live community forums.** What the skill monitors is unchanged.
- **`CLAUDE.md` documents the standard** the changes above follow: an access barrier is an outcome to report, never a trigger to escalate, with the two skills that already handle it correctly named as the model to copy.

## [1.6.1] - 2026-08-10

### Changed
- **`interface.shortDescription` is now "Expert web search for agents"**, replacing "Live web search for AI agents".
- **`interface.longDescription` opens on accuracy and cost**, replacing "Nimble gives agents live access to the public web." with "Nimble gives agents governed, accurate access to the public web, at a lower token cost per answer." The rest of the paragraph is unchanged; it is now 639 characters.

Only `.codex-plugin/plugin.json` carries an `interface` block, so it is the only file whose copy changes; the rest of this release is the 1.6.1 version bump. The shared `description` remains byte-identical across all five plugin manifests and `marketplace.json`.

## [1.6.0] - 2026-08-10

### Changed
- **Plugin listing copy is now consistent across every manifest.** The same `description` is shared by all five plugin manifests and `marketplace.json`, and it now leads with live web search rather than data extraction. Trimmed from 397 to 313 characters.
- **`displayName` is now `Nimble`**, replacing `Nimble Web Data Toolkit` in `.cursor-plugin/plugin.json` and `.codex-plugin/plugin.json`. The plugin `name` is unchanged at `nimble`, so every skill identifier, skills CLI `--skill <name>` invocation, and MCP tool prefix keeps working.
- **`interface.shortDescription` is now "Live web search for AI agents"**, and `interface.longDescription` is 591 characters, down from 1638. It describes what each capability returns rather than how it works internally.
- **`interface.defaultPrompt` no longer uses internal product vocabulary.** The starter prompts are phrased as questions a new user would actually ask.
- **Categories reconciled.** `.codex-plugin/plugin.json` moves from `Data & Analytics` to `Developer Tools` and `marketplace.json` from `data` to `development`; `.cursor-plugin/plugin.json` was already `developer-tools`.

## [1.5.0] - 2026-08-09

### Added
- **Conformance with [Agent Plugins v1.0.0](https://agent-plugins.org/)**, the vendor-neutral package format for Agent Skills and MCP servers used by VS Code, Cursor, GitHub Copilot, Kiro, and ChatGPT & Codex. A root `plugin.json` carries the portable manifest with the canonical `$schema` and only the permitted fields, and root `mcp.json` carries the portable MCP config. The `skills/` tree already conformed. This is additive: no current consumer reads a root `plugin.json`, so the four per-client manifests keep working untouched.
- **Portable-package CI gates in `scripts/check-plugin-manifests.py`.** The manifest is checked for the exact `$schema`, the required fields, the closed field set, the name pattern and length, the restricted `author` sub-keys, and keyword and extension types. The MCP config is checked for the exact `$schema`, the two permitted top-level keys, and a transport from `stdio` / `streamable-http` / `sse` with its required field. `scripts/tag-release.sh` covers the new manifest, taking version parity to 22 references.

### Changed
- **Root `mcp.json` now declares native Streamable HTTP.** It previously held the superseded `mcp-remote` stdio shim with a bearer token in argv, so a client reading the portable canonical path got the retired pattern instead of OAuth. `.mcp.json` is unchanged — it declares `"type": "http"`, which the portable schema rejects, and it is the file Claude Code auto-registers as a Connector. The two describe one endpoint in mutually exclusive vocabularies and are kept separate deliberately; the portable schema sets `additionalProperties: false` at the root and on every server, so one file could not carry both.
- **Corrected the platform-compatibility table.** It listed root `mcp.json` as Cursor's MCP config. Cursor reads the user's own `.cursor/mcp.json`; nothing in this repository loads root `mcp.json`. `README.md` and `CLAUDE.md` now document the vocabulary split so the files are not merged later.

## [1.4.0] - 2026-08-09

### Added
- **xAI/Grok plugin layer.** New `.grok-plugin/plugin.json` declares the shared `./skills/` tree to Grok Build. Verified against xAI's own `scripts/plugin_catalog.py`: the plugin now indexes 15 skills, 2 agents, 1 command, and 1 HTTP MCP server. No Grok-only skill copies, no second repository — the marketplace is an index, so distribution is one catalog entry in xAI's repo pinning a commit from this one.
- **`mcpServers` drift assertion in `scripts/check-plugin-manifests.py`.** The Grok manifest declares its MCP server as an inline object rather than as a path to `.mcp.json`, which duplicates one server config. The checker now asserts the two copies agree — matching server names and identical config — and fails if the Grok manifest is changed to a path declaration. Verified against fixtures for URL drift, a server present in only one file, and the path-declaration case.

### Changed
- **`scripts/tag-release.sh` also asserts `.grok-plugin/plugin.json`.** All five manifests, the README badge, and every skill's frontmatter must agree on the version, so a partial bump fails CI.
- `README.md`, `CLAUDE.md`, and `CONTRIBUTING.md` document Grok as a fourth packaging target, including why the Grok manifest declares MCP inline. xAI's indexer reads only the `mcpServers` key out of a `.mcp.json` file, and this repo's is a bare server map, so a path declaration would index zero servers and the Grok listing would claim the plugin ships no MCP server. Declaring inline is also what keeps `.mcp.json` byte-identical, preserving Claude Code's Connector registration over native HTTP with OAuth.

## [1.3.0] - 2026-08-06

### Added
- **OpenAI/Codex plugin layer.** New `.codex-plugin/plugin.json` declares `skills` as the single `./skills/` string path (an array is rejected with `plugin_skills_path_wrong_type`), `mcpServers` pointing at the existing root `.mcp.json`, and an `interface` block carrying the listing metadata: display name, short and long descriptions, developer name, category, capabilities, brand colors, three starter prompts, and the required `logo` and `composerIcon` assets. The long description and `capabilities` separate the four data capabilities explicitly — Search, Extract, Extraction Templates, and Web Search Agents — alongside Map and Crawl. The shared skill tree, the hosted MCP configuration, and all Claude, Cursor, and CLI behavior are unchanged; no OpenAI-only skill copies were added.
- **Nimble logo** in `assets/` at the repository root, referenced by `interface.logo` and `interface.composerIcon`. Square 200×200 PNG, satisfying the square, minimum 48×48, maximum 4096×4096, and 5 MiB asset gates.
- **`scripts/check-plugin-manifests.py`.** Validates the manifest fields the structure check and a JSON parse both pass straight over: `skills` declared as a string rather than an array, the required `logo` and `composerIcon` assets and their dimensions read from the file header, brand-color contrast against both the light and dark surfaces, the `category` enum, and the display-name, description, and starter-prompt length limits. Each check is named after the error code OpenAI would raise, so a CI failure maps onto the published submission-error reference directly. Standard library only — no new dependency.
- **`scripts/check-plugin-structure.sh` and a `Plugin packaging` CI workflow.** Asserts every `SKILL.md` is an immediate child of `skills/`, that no `SKILL.md` exists under any `references/` directory, that each skill's frontmatter `name` matches its directory, that `<plugin>:<skill>` stays within 64 characters, that frontmatter is present and closed, that descriptions stay within 1024 characters, and that `marketplace.json` enumerates exactly the skills that exist. Runtime discovery is recursive on both Claude Code and Codex, so these violations work locally while blocking OpenAI submission and silently emptying the xAI index — a CI gate is the only thing that surfaces them.

### Changed
- **Reference documents under `skills/nimble-web-expert/references/` are now named `reference.md` instead of `SKILL.md`.** The seven affected documents cover Search, Extract, Extraction Templates, Web Search Agents, Map, Crawl, and Tasks. A `.codex-plugin/plugin.json` is read as a Legacy-format manifest whose loader scans for `SKILL.md` recursively, so these progressive-disclosure documents registered as seven extra skills in the model-visible catalog — 22 instead of 15. Every pointer was updated across `CLAUDE.md`, `_shared/nimble-playbook.md` and its synced copies, `nimble-web-expert`'s `SKILL.md`, `README.md`, `rules/nimble-web-expert.mdc`, and `references/batch-patterns.md`. Directory names are unchanged, so no skill identifier moves.
- **`scripts/tag-release.sh` also asserts `.codex-plugin/plugin.json`.** All four manifests, the README badge, and every skill's frontmatter must agree, so a partial bump fails CI instead of shipping manifests that disagree about the version.
- **Trimmed the `brand-mention-monitor` and `launch-monitor` descriptions** to 1006 and 1005 characters, from 1102 and 1072. Both exceeded the 1024-character cap and would have been rejected with `skill_description_too_long`. Only descriptive prose was removed — every trigger phrase and every negative trigger is intact.

## [1.2.0] - 2026-08-05

### Changed
- **Flattened the skills tree.** All 15 skills are now direct children of `skills/` instead of being grouped into vertical subdirectories (`business-research/`, `data-platforms/`, `healthcare/`, `human-resources/`, `marketing/`, `productivity/`, `seo/`, `web-search-tools/`). **Skill directory names are unchanged**, so every skill identifier (`nimble:competitor-intel`, `nimble:meeting-prep`, …) and every skills CLI `--skill <name>` invocation keeps working exactly as before. Both plugin platforms require the flat layout: OpenAI/Codex rejects nested skill directories at submission (`skill_manifest_nested`, `skill_manifest_missing`), and xAI indexes only direct children of `skills/`. Runtime discovery in Claude Code and Codex is recursive, so the previous layout worked locally while being absent from both catalogs.
- **Verticals are now recorded as `metadata.category`** in each skill's `SKILL.md` frontmatter rather than as directory names. The README skills table keeps the same categories and links to each skill directly.
- `.claude-plugin/plugin.json` `skills` is now a single `./skills/` entry instead of eight vertical paths; `.claude-plugin/marketplace.json` lists the 15 flat skill paths. `.cursor-plugin/plugin.json` was already pointing at `./skills/` and is unchanged.
- `scripts/sync-shared.sh` globs `skills/*/references` instead of `skills/*/*/references`.
- `CONTRIBUTING.md` now instructs contributors to create skills directly under `skills/` and set `metadata.category`, and to register them in `marketplace.json` only — the plugin manifests no longer need a per-skill path.
- `CLAUDE.md` documents the flat-tree requirement and both platforms' constraints so the layout can't silently regress.

### Fixed
- Broken relative link in `skills/nimble-web-expert/README.md` — `../../README.md` resolved to a nonexistent `skills/README.md` at the previous nesting depth and now resolves to the root README.

## [1.1.0] - 2026-07-29

### Added
- **Three Web Search Agent run modes, taught and routed.** The canonical WSA reference and the shared playbook now lead with a mode decision table: **named create-or-reuse** (`agents run --agent-name <name>`, no agent ID — the default for skills, since a repeated name resolves to the same `web_search_agent_id`), **explicit agent** (`agents:runs create --agent-id <id>`), and **caller-anonymous** (`agents run` with neither, which still returns a generated `web_search_agent_id`). Documented the routing trap behind it: `agents:runs create` **requires** `--agent-id` and ignores `--agent-name`, so Modes 1 and 3 must go through `nimble agents run`.
- **`use_case` locking semantics.** `research` / `enrichment` / `dataset_building` are documented exactly. `use_case` is stored when the agent is created (including on a Mode 1 first call), accepted as a no-op when it matches an existing agent, and rejected when it differs — it is not a per-run override. Also documented the two server-side rules that come with `dataset_building`: an `output_schema` is required, and effort must be `high` or above.
- **Run-level `skill` override.** Against an existing agent, `--skill` applies to that run only and leaves stored config untouched; on the call that *creates* the agent, `--skill` and `--use-case` become its stored configuration instead.
- **Verified live-progress documentation.** On the CLI, `--enable-events` plus `agents:runs stream-events` emits `task_run.state` / `task_run.progress_msg.*` / `task_run.progress_stats` events and **closes on its own** at a terminal state (`--max-items <n>` closes it after `n` events). The stream never carries the output — `agents:runs result` is still required. On production MCP the documented approach is bounded status polling, verified separately rather than assumed from the CLI behavior.
- **Error table for the run contract** — `409` "Run still active", `404` run/agent mismatch, the four distinct `422` shapes (locked `use_case`, invalid enum, missing `dataset_building` schema, effort too low), the `sources` shape rejection, and the `Required flag "agent-id" not set` routing mistake.

### Added
- **Routing eval for `nimble-web-expert`** (`scripts/run-routing-eval.py` + `evals/nimble-web-expert-routing.json`). Ten cases assert which capability the routing guidance selects for a given prompt, and whether the researched-report/quick-scan fork is offered. The runner reads the routing text out of SKILL.md at run time, so the eval and the doc can't drift; it makes no Nimble calls, so it needs no API key and spends no credits. Currently 10/10, unanimous over three runs per case. It earned its keep immediately: it caught that `dataset_building`'s `high`+ effort floor was documented only in the on-demand reference, leaving the fork rule undecidable at routing time — now stated inline.

### Changed
- **`nimble-web-expert` routing split into two gates.** Gate A asks where the data lives (URL → `extract`, site + item → Extraction Template, sitemap → `map`, section → `crawl`); anything with no location signal — and any named site with no template — falls through to Gate B, which asks what the user wants back. `nimble search` returns raw material to skim; a Web Search Agent returns a finished, cited answer, and the prompt's deliverable noun decides which. Previously the routing table keyed only on input shape, so a request like "create a report on X" carried no distinguishing signal and defaulted to `search` — the flat table has been replaced, the core-principles bullet no longer contradicts it, a lexical trigger table was added, and a guardrail now forbids answering a synthesis deliverable with raw search results.
- **The expensive fork is now offered rather than silently taken.** When Gate B lands on a Web Search Agent at `high` effort or above, the skill offers one `AskUserQuestion` — researched report (minutes, cited) vs quick scan (`nimble search`, seconds) — instead of picking for the user. Below `high` it just runs. Web Search Agent runs must also announce their expected duration and narrate progress, since on MCP progress comes from bounded polling and an un-narrated multi-minute run reads as a hang. Added "Research & report" to the ambiguous-request options, which previously offered no path to a Web Search Agent at all.
- **CLI prerequisite raised to 1.2.0**, the first release exposing the complete run contract. Updated in the playbook transport table, the onboarding install/upgrade flow, and the `nimble-web-expert` description.
- **Corrected the `use_case` enum.** The stale value `data_enrichment` is replaced with the released `enrichment` everywhere.
- **Documented the real `--sources` shape.** `allow` / `block` are arrays of ordered source groups (`{title, domains, order}`); `prioritize` / `avoid` are plain guidance strings. The previous docs implied a single uniform shape, which the API rejects.
- **Separated enrichment input from output shape.** `--input-data` carries the rows you already have; `--output-schema` describes the shape of the answer. Enriching several rows needs an **array** schema — an object schema returns a single object. Fields carried in from `input_data` come back as `confidence: "pre_existing"` with no citations and must not be presented as sourced findings.
- **Discovery is client-side filtering everywhere.** `agents list` and `agents:templates list` take no server-side search term, matching the already-documented `extract:templates list` behavior.
- **Transport differences are now documented per capability** rather than assumed parity. Modes 1 and 2, `use_case`, `skill`, `sources`, `output_schema`, `input_data`, and `effort` work the same on both transports. Three CLI-path capabilities have a documented MCP approach instead: `enable_events`/`stream-events` → bounded status polling; `previous_interaction_id` → restate prior context in `input`; and Mode 3 → pass an `agent_name`, since `nimble_agents_run` requires `agent_id` or `agent_name`. Added `nimble_agents_get` to the `nimble-web-expert` MCP allow-list so an agent's stored `use_case` can be checked before a run.
- **Attribution unchanged** — `--client-source nimble-agent-skills` on every CLI call; production MCP still exposes no integration-specific attribution parameter, so the managed-transport exception is retained.

### Verified
Every command, parameter, and error documented above was exercised against live services — nothing was inferred from SDK types or `--help` output.

**On CLI 1.2.0:** all three run modes; same-name reuse returning the same agent ID; a run-level `skill` override leaving stored config untouched; a locked-`use_case` rejection; a structured `enrichment` run with `input_data` + `output_schema` + `sources`; event streaming to self-termination, plus a capped stream (`--max-items`) confirmed not to cancel its run; terminal result retrieval with trust/citations; and the not-ready (`409`) and validation-error (`422`) paths, including the `sources` group `title` requirement.

**On production MCP:** Modes 1 and 2, status polling, and result retrieval with trust metadata. Mode 3 was probed too: `nimble_agents_run` takes `agent_id` or `agent_name`, so the transport table routes Mode 3 to a named agent on MCP rather than claiming blanket parity.

## [1.0.0] - 2026-07-22

### Changed
- **Migrated the plugin to Nimble's current web-data surface (CLI 1.1.0+ / production MCP).** The taxonomy is now Search · Extract · **Extraction Templates** · **Web Search Agents** · Map · Crawl, using Nimble's own product names. `nimble-web-expert` was reworked around this taxonomy and the Ask-Nimble tool-selection model (including the "no template for a site → use a Web Search Agent" rule and the Web Search Agent reuse-priority chain). Added `references/nimble-extract-templates/` (existing-only discover/inspect/run) and reworked `references/nimble-agents/` into the Web Search Agents / Agent API V2 lifecycle (`agents` / `agents:templates` / `agents:runs`) with the agent-authoring schema and per-claim trust/citation metadata.
- **Repointed every skill off the removed singular `nimble agent` command group.** CLI 1.1.0 replaced it with `extract:templates *` (structured site scrapers — the old `amazon_pdp`/`google_maps`/`yelp`/NPI-style agents) and `agents:runs *` (open-ended research). Business, healthcare, marketing, HR, and SEO skills now discover via `extract:templates list` + client-side filter (the `--search` flag is gone) and run via `extract:templates run`. The response envelope is unchanged (`data.parsing`).
- **Request attribution** is now the stable integration tag `nimble-agent-skills`, carried on the CLI path via `--client-source` / `CLIENT_SOURCE`. MCP requests are attributed at the transport level, so the CLI path is used when per-integration attribution matters.

### Removed
- **`nimble-agent-builder` skill** — removed entirely. Building/publishing new templates or agents is out of scope for the plugin; use existing Extraction Templates and Web Search Agents, or the Nimble app to author new ones. Removed from both plugin manifests and the marketplace.

## [0.25.0] - 2026-06-24

### Added
- **`launch-monitor` skill** in `marketing/` — monitors press, social, developer communities, and competitor channels around a product launch, tracking sentiment, flagging mischaracterizations, surfacing competitor responses, and recommending actions in real time. Delivers a Response War Room dashboard with a live signal feed, mischaracterization tracker, competitor response panel, and sentiment velocity chart. Ships with `references/template.html` and `references/sources.md`.

## [0.24.0] - 2026-06-24

### Added
- **`brand-mention-monitor` skill** in `marketing/` — scans Reddit, X, LinkedIn, Instagram, TikTok, YouTube, blogs, news, and review platforms for brand mentions, scores each on reach/velocity/sentiment/risk-topic match, and buckets into Crisis / Watch / Engage / Log with routing and response windows. Ships with `references/template.html` (interactive triage console) and `references/sources.md` (per-platform query templates).

## [0.23.0] - 2026-06-14

### Changed
- **`nimble-databricks-data-products` — SQL-native agent discovery.** Replaced the `nimble agent get` CLI introspection with the new `nimble_agent_describe()` Unity Catalog SQL function, so the full discovery path runs through SQL (`nimble_agent_list()` → `nimble_agent_describe()` → `nimble_agent_run()`) with no `nimble` CLI dependency. `references/nimble-agents.md` §2 now reads inputs via `nimble_agent_describe('<agent>')` and splits input discovery (from `describe`) from output-field discovery (the §2.5 run-probe). `SKILL.md` updates the "discover, don't assume" golden rule and Phase 2, and drops `Bash(nimble:*)` from `allowed-tools` (it existed only for `nimble agent get`). This removes the skill's only hard `nimble`-CLI dependency for discovery — the Phase 0 unblock for packaging it into Databricks Genie Code (SQL/notebook-native, no shell). Requires the `nimble_agent_describe` UDTF from the Nimble cookbook.

## [0.22.0] - 2026-06-12

### Added
- **`nimble-databricks-data-products` skill** in a new **`data-platforms/`** vertical — turns a one-line brief (e.g. "pricing comparison on dog products from Amazon and Walmart in Databricks") into working Databricks data products (Delta tables, an AI/BI dashboard, and/or a deployed app), end to end — equally for production data products or quick demos. It runs Phase 0 preflight (auth, warehouse, integration gate, writable-schema confirm), discovers the right Nimble agents at runtime via the `nimble_integration` Unity Catalog functions (never hardcoded), ingests live web data into Delta tables using a **control-table + correlated `LATERAL nimble_agent_run`** pattern (one set-based, expandable INSERT — not per-keyword files), and produces an **AI/BI dashboard** and/or a **deployed Databricks App**, branded "Powered by Nimble". Bundles reference cookbooks (preflight, agent discovery/ingest, Lakeview dashboard, AppKit app, branding, official-`databricks-*`-skill delegation map, integration-install fallback), helper scripts (`build_dashboard.py` for one-shot dashboard creation, `ingest.sh` for async statement fan-out), and the Nimble logo asset. Encodes hard-won gotchas: defensive numeric casts for currency-string prices, per-agent localization, probe-before-fan-out, reconcile-against-control-table verification, Lakeview JSON pitfalls, and AppKit numeric-string / light-mode fixes. Registered in `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json`, and `.claude-plugin/marketplace.json`.

## [0.21.3] - 2026-05-27

### Fixed
- **Cowork / claude.ai connector detection & hallucinated auth flows** — in those hosts the plugin is often installed while its MCP connector isn't connected. The previous guidance was reactive ("if the first call errors, then guide"), so agents fired a data call, got back an OAuth authorization URL, and improvised a fabricated recovery flow ("paste the full URL from your address bar back here and I'll complete the connection"). The fix makes connection verification a **proactive preflight** (one read-only `nimble_agents_list` probe before any work), **corrects the connect path** everywhere to `Customize → Connectors → Nimble → Connect → browser login` (superseding the 0.21.1 `Personal plugins → … → Add to your team` wording), adds an **inline sign-up** note for users without a Nimble account, and adds a **hard anti-hallucination rule** (present any "Authorize" link verbatim and stop; never invent a completion step; never claim tools "will activate" then call them in the same turn). Touches `_shared/` canonical sources, all 11 synced business-skill `references/` directories, both core skills' `SKILL.md` + `rules/setup.md`, and `README.md`.
- **Missing probe-tool permission** — added `mcp__plugin_nimble_nimble__nimble_agents_list` to `nimble-agent-builder`'s `allowed-tools` so it can actually run the mandated preflight probe in MCP-only hosts.
- **Dangling reference** — both core `SKILL.md` files pointed connector guidance at a `references/profile-and-onboarding.md` that doesn't exist in those skills; guidance is now self-contained and points to `rules/setup.md`.

## [0.21.1] - 2026-05-13

### Fixed
- **Cowork onboarding** — when the plugin is installed but the connector isn't activated yet (typical Cowork / claude.ai first-run state), the skills were silently falling back to WebFetch instead of guiding the user to activate. The fix adds a dedicated "plugin installed but connector not activated" state to the transport-selection table in `_shared/nimble-playbook.md`, a matching sub-section in `_shared/profile-and-onboarding.md`, and an explicit hard-stop rule in both core SKILL.md files. When this state is detected, the skill now surfaces verbatim instructions: `Customize → Personal plugins → Nimble → Connectors → Add to your team`, then stops. WebFetch / WebSearch / curl substitution is explicitly forbidden. Synced into all 11 business-skill `references/` directories via `scripts/sync-shared.sh`.

## [0.21.0] - 2026-05-13

### Changed
- **MCP server ID renamed to `nimble`** (was `nimble-mcp-server`) across `.mcp.json`, `mcp.json` (Cursor), README, both core-skill SKILL.md `allowed-tools` whitelists, the `claude mcp list` health check, and all CLI→MCP mapping tables in `nimble-agent-builder`. New tool prefix: `mcp__plugin_nimble_nimble__*`. Aligns with the lowercase server-ID convention used by every Anthropic-official plugin (linear, github, asana, etc.).
- **Onboarding rewritten around the plugin install path.** Every install instruction now leads with `/plugin install nimble` for any Claude product (Claude Code, Claude Cowork, claude.ai) — the plugin's `.mcp.json` auto-registers as a Connector in `Customize → Personal plugins → Nimble → Connectors`, and OAuth handles auth on first tool call. Updated `_shared/nimble-playbook.md` (Transport Selection block), `_shared/profile-and-onboarding.md` (prerequisite-check flow), `README.md`, `nimble-agent-builder/README.md`, both `rules/setup.md` files, and both core skills' Prerequisites sections. Synced into all 11 business-skill `references/` folders via `scripts/sync-shared.sh`.
- **Transport selection is now explicit.** Skills pick CLI or MCP at session start (`nimble --version` → CLI; `claude mcp list | grep nimble` → plugin MCP) and stick with it for the session.
- **CLI package name corrected** in onboarding docs: `@nimbleway/cli` → `@nimble-way/nimble-cli` (the actual published package).

## [0.20.0] - 2026-05-13

### Changed
- **Plugin MCP config** — migrated `.mcp.json` from the `mcp-remote` stdio shim with bearer-token header to native HTTP transport with OAuth (`type: "http"`, `url`, no headers). Matches the canonical pattern in `anthropics/claude-plugins-official` (Linear, Asana). Removes the `mcp-remote` cold-start and the `${NIMBLE_API_KEY}` header — Claude Code now drives the full OAuth 2.1 + PKCE + Dynamic Client Registration flow against `mcp.nimbleway.com` automatically. Root-level `mcp.json` preserved for Cursor compatibility.

## [0.19.0] - 2026-04-20

### Added
- **Human Resources vertical** (`skills/human-resources/`) — new vertical for HR and recruiting workflows; scoped to cover future skills like comp-analysis, interview-prep, and onboarding
- **talent-sourcing** — distribution step (Step 8) added; skill now offers Notion/Slack report delivery via connector detection pattern from `memory-and-distribution.md`

### Changed
- Renamed `skills/talent/` → `skills/human-resources/` — "talent" was ambiguous; human-resources is the standard term and the right scope for the vertical
- Updated `.claude-plugin/plugin.json` and `marketplace.json` to reference `./skills/human-resources/`

## [0.18.0] - 2026-04-13

### Added
- **`seo-intel`** — single-skill SEO intelligence toolkit covering the full lifecycle via 7 router-dispatched workflows: keyword research, rank tracking, technical site audit, content gap analysis, competitor keyword reverse-engineering, AI visibility measurement (ChatGPT, Perplexity, Google AI, Gemini, Grok), and GitHub repository SEO. One install, one entry point — intent detection routes to the right workflow, and workflows chain naturally across a session.

### Changed
- **`_shared/`** — removed `ai-platform-profiles.md` (only SEO-specific) and `output-quality.md` (marginal value, overlaps playbook) from the shared sync set

## [0.17.0] - 2026-04-07

### Added
- **Two-tier wiki index** — global `index.md` (one line per directory) + per-directory `{dir}/index.md` catalogs for scalable entity lookup
- **Chronological activity log** (`log.md`) — append-only timestamped record of skill runs and findings, rotated at 90 days
- **Cross-entity references** — Obsidian-compatible `[[path/entity]]` wiki links between related entities (people → companies, competitors → competitors)
- **Ad-hoc insights** — "save this" / "remember that" files insights into relevant entity pages with `[ad-hoc]` tags
- **Cross-entity synthesis pages** (`synthesis/`) — dynamically created when patterns emerge across 3+ entities, with YAML source tracking for deterministic staleness detection
- **Research backlog** (`backlog.md`) — tracks knowledge gaps and unanswered questions across skill runs

### Changed
- All 9 business skills now run 5 preflight calls (added index load) and reference wiki update patterns in their save steps
- **competitor-intel** — new Step 7.5 generates synthesis pages using `nimble-analyst` agent; save step adds cross-references and appends to backlog
- **meeting-prep** — preflight follows cross-references from person files to load related competitor/company context
- **company-deep-dive** — save step adds cross-references for discovered people and related competitors
- Bootstrapping now creates `synthesis/` directory alongside existing entity directories

## [0.16.0] - 2026-04-06

### Changed
- All 5 business skills now discover WSAs dynamically at runtime via `nimble agent list --search` instead of hardcoding agent names
- **local-places** — replaced 10 hardcoded WSA names across Steps 4-7 with a new WSA Discovery step (Step 4) that discovers, classifies, and caches WSAs for all phases
- **competitor-intel**, **company-deep-dive**, **meeting-prep**, **competitor-positioning** — added slim WSA discovery step before main execution, prioritizing search/extract/crawl/map WSAs
- `wsa-pipeline.md` reference converted from static WSA inventory to discovery strategy document
- Added sibling skill suggestions to follow-up sections across all business skills
- Fixed weakness language in competitor-positioning battlecard template

## [0.15.1] - 2026-04-06

### Changed
- All 5 business skills now reference Scaled Execution pattern from `nimble-playbook.md` with call estimation guidance
- Added explicit 500 retry and timeout handling to error sections of company-deep-dive, meeting-prep, competitor-positioning, local-places, and competitor-intel

## [0.15.0] - 2026-04-05

### Added
- **healthcare-providers-verify** skill — cross-references provider data against authoritative sources (NPI registry, state licensing boards) for accuracy verification

## [0.14.0] - 2026-04-05

### Added
- **healthcare-providers-enrich** skill — enriches extracted provider records with reviews, credentials, and contact info from multiple web sources

## [0.13.0] - 2026-04-05

### Added
- **healthcare-providers-extract** skill — first skill in the `healthcare/` vertical; extracts structured practitioner directories from any web source using dynamic WSA discovery

### Changed
- Fixed `--shared-inputs` YAML syntax in shared playbook
- Strengthened entity dedup normalization rules

## [0.12.1] - 2026-04-05

### Added
- Audit mode for **market-finder** skill — validates a reference list against live web data, scores market presence, and produces gap analysis

## [0.12.0] - 2026-04-05

### Added
- **market-finder** skill in `business-research/` — discovers all businesses of a given type in any geography using Nimble WSAs
- 6 vertical presets (Healthcare, SaaS, Restaurants, Legal, Auto/Home, Custom) with dynamic WSA discovery
- SaaS treated as first-class vertical with two-pass discovery and funding verification
- Shared "Scaled Execution" pattern added to `_shared/nimble-playbook.md` (tiered: individual → batch → multi-batch → confirmation gate)

## [0.11.0] - 2026-04-05

### Added
- **local-places** skill in `productivity/` — discovers, enriches, and scores local businesses using Nimble WSAs (Google Maps, Yelp, Facebook, Instagram, DoorDash, Uber Eats)
- Skill-specific WSA pipeline reference with category detection, location disambiguation, and interactive Leaflet.js map generation

## [0.10.2] - 2026-04-03

### Added
- `CONTRIBUTING.md` with contributor guidelines
- Shared patterns and conventions for new skill development

### Changed
- Rewrote README with category-level skill table
- Fixed sync script for shared reference distribution

## [0.10.1] - 2026-04-02

### Added
- `CLAUDE.md` with repo context, skill authoring rules, and conventions

### Changed
- Added agent CLI commands (`nimble agent list`, `nimble agent get`, `nimble agent run`) to all business skill playbooks
- Added MCP fallback table and fixed `agent get` flag syntax
- Updated plugin descriptions across both manifests

## [0.10.0] - 2026-03-30

### Changed
- Grouped skills into vertical directories: `business-research/`, `healthcare/`, `marketing/`, `productivity/`, `web-search-tools/`
- Updated `plugin.json` and `marketplace.json` for grouped directory structure
- Standardized author metadata across all skills

## [0.9.0] - 2026-03-26

### Added
- **Business skills foundation** — shared references (`_shared/nimble-playbook.md`, `profile-and-onboarding.md`, `memory-and-distribution.md`), custom sub-agents (`nimble-researcher`, `nimble-analyst`)
- **competitor-intel** skill — ongoing competitor monitoring with signal classification and delta detection
- **company-deep-dive** skill — 360-degree company research from web sources
- **meeting-prep** skill — attendee research and meeting briefings with calendar detection
- **competitor-positioning** skill — marketing-focused positioning analysis with before/after change tracking

### Changed
- Added signal date validation to filter stale events from reports
- Added value positioning section to meeting-prep briefings
- Enforced DRY across all business skills: replaced `site:` operator with `--include-domain`, standardized placeholder names, added same-day detection

## [0.8.0] - 2026-03-08

### Changed
- **nimble-agents** skill renamed to **nimble-agent-builder** — clearer name that reflects its purpose (build, discover, and run structured-data agents)
  - Folder: `skills/nimble-agents/` → `skills/nimble-agent-builder/`
  - YAML `name:` field updated from `nimble-agents` to `nimble-agent-builder`
- **nimble-web-expert** skill — major structural overhaul (v2.0.0)
  - Rewritten as thin hub (~430 lines) with 12 load-on-demand reference files under `references/`
  - References reorganised into subfolders: `nimble-agents/`, `nimble-crawl/`, `nimble-extract/`, `nimble-map/`, `nimble-search/`
  - Added YAML `argument-hint`, `allowed-tools` (9 tools), `license`, and `metadata` fields
  - Added `$ARGUMENTS` variable at top of skill body
  - Added **Core principles** section (10 hard rules replacing prose CRITICAL BEHAVIOR block)
  - Added **Response shapes** table (all command/flag combinations with output shape and access pattern)
  - Added **Final response format** (Step 4 summary table + attribution)
  - Added **Guardrails** section (11 NEVER/hard rules consolidated at bottom)
  - Added `run_in_background=False` rule for all Task agents
  - Added Hard 429 rule and hard retry limit (max 2 on error)
  - Added AskUserQuestion format constraints: header ≤12 chars, label 1–5 words, `(Recommended)` first
  - All reference files gained YAML frontmatter (`name`, `description`)
  - Playwright added as free Tier 6 alternative to browser-use
  - Nimble Docs MCP section added (`claude mcp add nimble-docs`)
- Version bumped to 0.8.0 across all plugin configs
- README.md updated with new skill name and directory structure

## [0.7.0] - 2026-02-28

### Added
- **nimble-web-expert** skill — extract-first scraping expert replacing `nimble-web-tools`
  - Lean SKILL.md (~500 lines) covering extract, search, map, crawl, parallelization, and example workflows
  - 5 reference files: parsing-schema, browser-actions, network-capture, search-focus-modes, error-handling
  - 2 rules files: nimble-web-expert.mdc (routing), output.md (security)
  - Render escalation tiers (1-5): static → render → stealth → browser actions → network capture
  - Geo targeting, parser schemas, XHR mode for public APIs

### Removed
- **nimble-web-tools** skill (fully replaced by `nimble-web-expert`)

### Changed
- Version bumped to 0.7.0 across all plugin configs
- README.md updated with new skill name, directory structure, and examples
- `rules/nimble-tools.mdc` updated to reference nimble-web-expert

## [0.6.1] - 2026-02-24

### Changed
- **nimble-agents** skill — comprehensive rewrite for MCP reliability and best practices
  - Fixed `allowed-tools` prefix (`mcp__plugin_nimble_nimble-mcp-server__` format)
  - Task agents now use `run_in_background=False` to preserve MCP access ([#13254](https://github.com/anthropics/claude-code/issues/13254))
  - Added MCP tool registry blocks to all Task prompt templates
  - Enforced `nimble_web_search` (MCP) as only search method — banned WebSearch, WebFetch, curl
  - Description rewritten to third-person with specific trigger phrases
  - Step 3 condensed; detailed content moved to `references/generate-update-and-publish.md`
  - Added anti-hallucination guardrails for subagent prompts
- Version bumped to 0.6.1 across all plugin configs
- Deduplicated `google_search` caveat in `error-recovery.md`

## [0.5.0] - 2026-02-23

### Added
- **nimble-web-tools** skill — replaces `nimble-web-search` with full Nimble CLI wrapper
  - `nimble search` — web search with 8 focus modes
  - `nimble extract` — extract content from any URL (JS rendering, geolocation, parsing)
  - `nimble map` — discover URLs and sitemaps on a website
  - `nimble crawl` — bulk crawl website sections with depth/path control

### Changed
- Skills now use Nimble CLI (`@nimble-way/nimble-cli`) instead of curl-based wrapper scripts
- Version bumped to 0.5.0 across all plugin configs
- `rules/nimble-tools.mdc` updated to reference `nimble-web-tools` skill
- README.md updated with CLI installation and new skill documentation

### Removed
- `nimble-web-search` skill (replaced by `nimble-web-tools`)
- `scripts/search.sh` and `scripts/validate-query.sh` curl wrapper scripts
- `examples/` and `references/` directories from old web-search skill

## [0.4.0] - 2026-02-18

### Added
- **nimble-agents** skill — find, generate, and run agents for structured data from any website
- `.cursor-plugin/plugin.json` — Cursor IDE plugin support
- `.mcp.json` / `mcp.json` — MCP server configuration for Claude Code and Cursor
- `rules/nimble-tools.mdc` — Cursor rule for preferring Nimble tools
- Multi-platform support: Claude Code, Cursor, and Vercel Agent Skills CLI

### Changed
- Plugin renamed from `nimble-web` to `nimble` (unified plugin)
- Version bumped to 0.4.0 across all skills and config files
- `.claude-plugin/plugin.json` updated with new name, description, and keywords
- `.claude-plugin/marketplace.json` updated to reflect unified plugin
- `.gitignore` updated to include `.cursor/`, `.claude/`, `*.bak`
- `README.md` rewritten to cover all installation channels

## [0.1.0] - 2025-01-01

### Added
- Initial release with `nimble-web-search` skill
- 8 focus modes: general, coding, news, academic, shopping, social, geo, location
- AI-powered answer generation
- Agent Skills standard compatibility
