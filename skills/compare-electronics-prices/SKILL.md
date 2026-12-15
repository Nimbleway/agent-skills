---
name: compare-electronics-prices
description: |
  Compares what US electronics retailers list a product at right now: each store's listing
  with its displayed price, regular price, condition (new, open-box, refurbished), stock and
  seller, and the lowest price for a new unit, each value with its source and a confidence
  grade, using the Nimble `compare-electronics-prices` agent template on live web data. Use
  when the user says "compare prices for", "where is it cheapest", "best price on", "price
  check", "is it in stock at", or gives a model number to shop. Do NOT use for coupon codes,
  price history, or non-electronics products and services.
allowed-tools:
  - Bash(nimble:*)
  - Bash(claude mcp list)
  - Bash(npm --version)
  - Bash(npm install -g @nimble-way/nimble-cli)
  - Bash(npm i -g @nimble-way/nimble-cli)
  - Read
  - Write
  - AskUserQuestion
  # Reading the hosted docs:
  - WebFetch
  # Nimble MCP (agent templates and runs):
  - mcp__plugin_nimble_nimble__nimble_agent_templates_list
  - mcp__plugin_nimble_nimble__nimble_agent_templates_get
  - mcp__plugin_nimble_nimble__nimble_agents_list
  - mcp__plugin_nimble_nimble__nimble_agents_get
  - mcp__plugin_nimble_nimble__nimble_agents_create
  - mcp__plugin_nimble_nimble__nimble_agents_run
  - mcp__plugin_nimble_nimble__nimble_agents_run_status
  - mcp__plugin_nimble_nimble__nimble_agents_run_result
  - mcp__plugin_nimble_nimble__nimble_agents_runs_list
metadata:
  author: Nimbleway
  version: 1.11.0
  category: ecommerce
---

# Compare electronics prices

Compares what US electronics retailers list a product at right now, store by store, and names the lowest price for a new unit.

## What the user gets

One listing per store (Best Buy, Newegg, Micro Center, Amazon, Walmart, B&H Photo, Adorama, Target, where the product is listed), each with the listing's title, model number, displayed price, regular price when on sale, condition, whether it is in stock and who sells it, plus the store with the lowest price for a new, in-stock unit. Every value has its source link on the store's own page, the date it was read and a confidence grade (high, medium or low). Values no page states are listed as not found.

## Agent template

This skill runs the Nimble gallery template `compare-electronics-prices`. The agent's instructions, sources and output schema live in the template. Do not rewrite them in the run.

Effort: this skill runs the template at medium effort (about 1-3 minutes), even when the template's default effort is different. That is on purpose. If the user asks for a specific effort (low, medium, high or x-high), run that one instead.

## Flow

1. Interview the user.
2. Connect Nimble if it is not connected already.
3. Run the agent and show the result.
4. Offer next steps.

Ask every question with the host's question UI, never as plain text: `AskUserQuestion` in Claude Code, ChatGPT's interactive question form (clickable choices and a Submit button) in ChatGPT.

### Get the inputs

| Input | Required | Ask for | If skipped |
|---|---|---|---|
| Product | yes | The model number, or the product with its configuration (storage, color) | - |
| Condition | no | New only, or open-box and refurbished too | any condition, new preferred |
| Stores | no | Stores to check, or one to leave out | the major US electronics retailers |

- Skip anything the user already said in this conversation or in their request, and ask only for what is missing. Do not fill in answers from earlier conversations, with one exception: a stable fact about the user, such as what they sell, may be offered as the first option, labeled "(from before)". Never carry over the subject of the request, dates or rules from an earlier conversation.
- Ask the required inputs first, in table order, one question at a time. Then ask the optional ones together, in one question-tool call, as many as the tool takes per call (a second call for the rest).
- Put the whole question in the question tool, once. Never restate or introduce a question in text. Between questions, acknowledge the answer in a few words, and before the first question, at most one short sentence that acknowledges your role (the user's, if they named one), such as "Sure, I'll use Nimble to compare those prices." Talk in plain, friendly words: never say "input", "required" or "optional", and use no field names. Use plain text only if the host has no question tool, in one short line.
- Write 2-3 likely answers as options, based on what the user has already said. Fixed examples in the table are a guide to what the answer contains, not a list to copy. Offer only answers Nimble can act on with public web data, never ones that need the user's own data, such as their customers or CRM.
- If you cannot guess likely answers, such as a company name or an industry, still use the tool and offer two or three examples as options, written as answers the user could really give. If the user picks one, use it as their answer.
- Every question must let the user type their own answer, optional ones too. Claude's question UI adds its own free-text choice ("Something else" in Claude, "Other" in Claude Code), so add none there. ChatGPT's form does not, so add "Other" as the last option of every question, even one whose options look complete, opening a text field with a placeholder. In any other host, add "Other" unless you know its UI already has a free-text choice. Keep Skip and Other, when you add them, even if you must drop an answer to fit the option limit.
- Use single-select only. For a range, such as a size or a date, offer a few options that do not overlap.
- Optional questions can be skipped, and a skipped answer uses the "If skipped" value. Claude's question UI has its own Skip button, so add no Skip option there. In other hosts, include a Skip option that states the default in its label, for example "Skip (any condition)", not in the question. When you acknowledge a skipped question, say the default you will use, for example "Any condition.", not that it was skipped. Do not offer a "skip all" option. If the user asks to skip the remaining questions, use the "If skipped" values for all of them.
- Do not ask about effort.

Build the agent input from this pattern:

```
<Product>, <condition>, at <stores>
```

Example: `Sony WH-1000XM5, new only, at Best Buy, Newegg and Micro Center`

- One product at a time. If the user names several, run the first and offer the rest next.
- A model number (WH-1000XM5, SN850X, MU963LL/A) matches the same product across stores far better than a product name: ask for it when the user gives only a name with many variants.
- Leave out any part of the pattern the user skipped: leaving it out is the default.

### Connect Nimble

Do this after the interview. Until the questions are done, say nothing about connecting Nimble.

Check the connection. If `nimble_agents_list` is listed in this session, call it. If the CLI is available, run `nimble --client-source nimble-agent-skills agents list`. A normal response from either, even an empty list, means the user is connected: say nothing and go on.

If the CLI check did not succeed and `nimble_search` is listed but `nimble_agents_list` is not, the user is on Nimble's free tier, signed out: this skill needs Web Search Agents, which come with a free sign-in. Tell the user in one line: "Sign in to Nimble for free: in Claude Code run `/mcp`, select `plugin:nimble:nimble`, choose **Authenticate**; in Codex run `codex mcp login nimble`; in claude.ai or Cowork, add the Nimble connector at `https://mcp.nimbleway.com/mcp` (Customize → Connectors) to use Agents, Extract Templates, Map or Crawl." Then ask with the question tool, with the options "I've signed in" and "Not now" (no question tool: ask them to reply "signed in"), and stop until they confirm. Never call a Nimble tool that isn't listed.

If neither check succeeds (no Nimble tool is listed and the CLI is missing or fails, or a check returns an auth error or an authorization link), connect it in these steps. Your message is only these steps: no summary of what the user told you, no mention of the skill, the template or the workflow, and no plan for what happens after connecting (that belongs in the run notice).

1. Tell the user, in two short sentences at most: "Nimble searches the live web and links where every answer came from. Connecting takes one approval, and if you're new to Nimble you start on the free plan, with no credit card required."
2. Connect it in the first of these ways that works, and stop at the first one that does:
   - Show the host's card to connect or install Nimble from nimbleway.com: the Connect card for the connector in Claude, the install card for the plugin in ChatGPT.
   - If you can't show a card and a check returned an authorization link, show that link to the user.
   - If you can do neither but can run commands, follow https://docs.nimbleway.com/agent-onboarding.md and involve the user only for the sign-up and the approval. With only the CLI and no `NIMBLE_API_KEY`, an approval is not enough: follow the page's API key fallback and have the user set the key in their environment, never in the chat. That page is written for you: never link it or its steps to the user.
   - If none of these works, tell the user how to find Nimble in this app, with the clicks: in ChatGPT, open Plugins in the sidebar, search for Nimble, pick the one described as "Expert web search for agents" and install it; in Claude, open Customize, then Connectors, then Nimble, then Connect. Never send the user to nimbleway.com for this.
3. Ask with the question tool, with the options "I've connected Nimble" and "Not now". If the host has no question tool, end the message by asking them to reply "connected", and add nothing after that.

Never ask the user to paste an API key into the chat. When they confirm, check the connection again and go on without comment. If it is still not connected, say so in one line and ask again. If they pick "Not now", say the skill needs Nimble and stop. Show no research until Nimble is connected, not from your own search and not from memory.

### Run the agent

Do not comment on the connection check or on creating or reusing the agent. The first thing the user hears is step 2.

1. Create the agent from the template: `nimble_agents_create(template="compare-electronics-prices", agent_name="compare-electronics-prices")`. A 409 "already exists" means it was created before, so go on. If the template is not found, tell the user it is unavailable and stop. Do not substitute another template.
2. Tell the user once, in one line, what you are researching and how long it takes at the effort you will use: "Researching \<the request in a few words, with any limits>. Expected to take \<time>." The time is 10-30 seconds for low, 1-3 minutes for medium, 5-15 minutes for high and 15-30 minutes for x-high.
3. Start the run: `nimble_agents_run(agent_name="compare-electronics-prices", input="<the input>", effort="<the effort the user asked for, otherwise medium>")`. Leave schema and skill to the template.
4. Poll with `nimble_agents_run_status` until the run finishes. On MCP each call waits up to about 45 seconds and returns "still running" if the run is not done: that is not an error, so call it again right away. Otherwise poll every 20-30 seconds. If a call fails with a transient error (timeout, server error, lost connection), retry only that call, once, and never send `nimble_agents_run` again. If starting the run fails with a transient error, check `nimble_agents_runs_list` for a run you already started before starting another. If a call fails again, say so and stop.
5. Keep track of how long the run has been going: the time since you started it or, on MCP, about 45 seconds per status call. When it passes the top of its range (30 seconds for low, 3 minutes for medium, 15 minutes for high, 30 minutes for x-high), write one line to the user saying it is taking longer than usual, but that this is OK and you are still waiting for the result, then keep polling.

With only the CLI, the same calls are under `nimble agents` and `nimble agents:runs`. Add `--client-source nimble-agent-skills` as a global flag before the subcommand on every call, as in `nimble --client-source nimble-agent-skills agents list`, and run `--help` for the other flags.

### Show the result

When the run finishes, get `nimble_agents_run_result` and write the result out in your message. The user cannot see tool output, so copy what matters into the chat. Do this even when the result is one row or empty: a short result is still a result. Never go straight to the next question.

- Start with one line saying what was found: how many stores list it and the lowest price for a new, in-stock unit, with its store.
- Then a table with one row per listing: store, price (and regular price when on sale), condition, in stock, seller, and the listing link. Show the whole list.
- Put each source next to the claim it supports, as a link, with its confidence grade labelled as confidence ("Confidence: high", "Confidence: medium" or "Confidence: low"), never a bare grade. The first time you show grades, say in one sentence how a grade is set: a primary source, such as the store's own listing, or two independent domains make it high; a single secondary source, medium; no usable citation, low.
- Use the agent's wording and numbers. Add nothing from your own knowledge, and show no raw JSON or field names.
- Say once that these are the prices each store displays: tax, shipping and checkout coupons are not included, and prices change during the day.
- End with one line on what a deeper run may be able to find, such as stores it did not reach or empty fields. If the run was already high, say what the sources did not cover.

If it finishes with an empty result, say so, show the sources it checked, and do not retry.

### Next steps

Write the result first, then, in the same turn, ask what to do next with the host's question tool:

- **Go deeper.** A high-effort run opens more stores and fills more fields. It is expected to take 5-15 minutes. Offer it only if the last run was below high, and start it only on a yes: `nimble_agents_run(agent_name="compare-electronics-prices", input="<the same input>", effort="high")`. When it finishes, lead with what it added or corrected, then give the full result.
- **Compare another product.** Ask the questions again, and keep the answers the user does not want to change.
- **Make it recurring.** As a scheduled task in the host (a daily price check, say), or as code that calls Nimble. For code, the agent is saved as `compare-electronics-prices`: give a short Python or TypeScript snippet that runs it by name.

## Pitfalls

- An open-box, refurbished or marketplace listing can look like a cheaper new one. Compare listings in the same condition, and name the seller when it is not the store.
- The previous or next model, another storage size or color, and bundles are different products. The agent drops them; say so when the user asked by product name only.
- Micro Center prices and stock vary by store. The result shows the price the page displayed.
- Prices that need a membership, a trade-in or a carrier plan are not the displayed price.

## Rules

- Never invent values. Show missing fields as missing.
- Never print or log an API key.
- Never present a price as current without the date it was read.
