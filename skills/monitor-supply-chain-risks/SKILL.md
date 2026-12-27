---
name: monitor-supply-chain-risks
description: |
  Finds the recent news events that could disrupt a supplier, material, region, port or
  shipping route (strikes, plant shutdowns, storms, tariffs, export controls, shortages):
  what happened, where, when, what it disrupts and whether it is still going on, each value
  with its source and a confidence grade, using the Nimble `monitor-supply-chain-risks` agent
  template on live web data. Use when the user says "supply chain risks", "supply chain
  news", "what could disrupt", "any disruption at [supplier or port]", "is [route] open",
  or "monitor my suppliers". Do NOT use for a company's credit or solvency (use
  credit-risk), for sanctions and ownership checks on a vendor (use kyc-screening), or for
  everything written about a company (use company-deep-dive).
allowed-tools:
  - Bash(nimble:*)
  - Bash(claude mcp list)
  - Bash(npm --version)
  - Read
  - Write
  - AskUserQuestion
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
  category: business-research
---

# Monitor supply chain risks

Finds the recent events that could disrupt a supply (a supplier, a material, a region, a port or a shipping route), with what each one affects and whether it is still going on.

## What the user gets

A dated list of events, newest first: what happened, the kind of risk (natural disaster, labor, logistics, plant outage, financial, trade policy, geopolitical, cyber, quality or recall, shortage or price, regulatory), where, what the source says it disrupts, whether it is ongoing, resolved, expected or unclear, and who published it. Every value links to its page and carries a confidence grade. Forecasts, opinion and vendor marketing are left out, and a value no page states (an effect, say) is listed as missing.

## Agent template

This skill runs the Nimble gallery template `monitor-supply-chain-risks`. The agent's instructions, sources and output schema live in the template. Do not rewrite them in the run.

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
| Subject | yes | The supplier, material, region, port or shipping route to watch | - |
| Time window | no | Past week, past month or past 3 months | the past 90 days first |
| Kind of risk | no | Strikes and labor, trade rules and tariffs, weather and disasters, or shortages and prices | any kind |

- Skip anything the user already said in this conversation or in their request, and ask only for what is missing. Do not fill in answers from earlier conversations, with one exception: a stable fact about the user, such as what they sell, may be offered as the first option, labeled "(from before)". Never carry over the subject of the request, dates or rules from an earlier conversation.
- Ask the required inputs first, in table order, one question at a time. Then ask the optional ones together, in one question-tool call, as many as the tool takes per call (a second call for the rest).
- Put the whole question in the question tool, once. Never restate or introduce a question in text. Between questions, acknowledge the answer in a few words, and before the first question, at most one short sentence that acknowledges your role (the user's, if they named one), such as "Sure, I'll use Nimble to be your supply chain risk assistant." Talk in plain, friendly words: never say "input", "required" or "optional", and use no field names. Use plain text only if the host has no question tool, in one short line.
- Write 2-3 likely answers as options, based on what the user has already said. Fixed examples in the table are a guide to what the answer contains, not a list to copy. Offer only answers Nimble can act on with public web data, never ones that need the user's own data, such as their supplier list or stock levels.
- If you cannot guess likely answers, such as a company name or an industry, still use the tool and offer two or three examples as options, written as answers the user could really give. If the user picks one, use it as their answer.
- Every question must let the user type their own answer, optional ones too. Claude's question UI adds its own free-text choice ("Something else" in Claude, "Other" in Claude Code), so add none there. ChatGPT's form does not, so add "Other" as the last option of every question, even one whose options look complete, opening a text field with a placeholder. In any other host, add "Other" unless you know its UI already has a free-text choice. Keep Skip and Other, when you add them, even if you must drop an answer to fit the option limit.
- Use single-select only. For a range, such as a size or a date, offer a few options that do not overlap.
- Optional questions can be skipped, and a skipped answer uses the "If skipped" value. Claude's question UI has its own Skip button, so add no Skip option there. In other hosts, include a Skip option that states the default in its label, for example "Skip (any location)", not in the question. When you acknowledge a skipped question, say the default you will use, for example "Any location.", not that it was skipped. Do not offer a "skip all" option. If the user asks to skip the remaining questions, use the "If skipped" values for all of them.
- Do not ask about effort.

Build the agent input from this pattern:

```
<Subject>, <time window>, <kind of risk>
```

Example: `TSMC, past month`

- One subject at a time. If the user names several suppliers or routes, run the first and offer the rest next. When a name is shared (a town, a port, a small supplier), add the country or the industry after it.
- Leave out any part of the pattern the user skipped: leaving it out is the default.

### Connect Nimble

Do this after the interview. Until the questions are done, say nothing about connecting Nimble.

Check the connection. If `nimble_agents_list` is listed in this session, call it. If the CLI is available, run `nimble --client-source nimble-agent-skills agents list`. A normal response from either, even an empty list, means the user is connected: say nothing and go on.

If the CLI check did not succeed and `nimble_search` is listed but `nimble_agents_list` is not, the user is on Nimble's free tier, signed out: this skill needs Web Search Agents, which come with a free sign-in. Tell the user in one line: "Sign in to Nimble for free: in Claude Code run `/mcp`, select `plugin:nimble:nimble`, choose **Authenticate**; in Codex run `codex mcp login nimble`; in claude.ai or Cowork, add the Nimble connector at `https://mcp.nimbleway.com/mcp` (Customize → Connectors) to use Agents, Extract Templates, Map or Crawl." Then ask with the question tool, with the options "I've signed in" and "Not now" (no question tool: ask them to reply "signed in"), and stop until they confirm. Never call a Nimble tool that isn't listed.

If neither check succeeds (no Nimble tool is listed and the CLI is missing or fails, or a check returns an auth error or an authorization link), connect it in these steps. Your message is only these steps: no summary of what the user told you, no mention of the skill, the template or the workflow, and no plan for what happens after connecting (that belongs in the run notice).

1. Tell the user, in two short sentences at most: "Nimble searches the live web and links where every answer came from. Connecting takes one approval, and if you're new to Nimble you start with a free trial."
2. Connect it in the first of these ways that works, and stop at the first one that does:
   - Show the host's card to connect or install Nimble from nimbleway.com: the Connect card for the connector in Claude, the install card for the plugin in ChatGPT.
   - If you can't show a card and a check returned an authorization link, show that link to the user.
   - If you can do neither but can run commands, use the CLI. If `nimble --version` fails, ask the user to install it themselves from https://docs.nimbleway.com/nimble-sdk/sdks/cli. If it is below 1.4.0, ask the user to update it from the same page. Check sign-in with `nimble whoami`; if it fails, ask the user to run `nimble login` themselves (it opens the browser). Never read or print an API key. Then check with `nimble --client-source nimble-agent-skills agents list`.
   - If none of these works, tell the user how to find Nimble in this app, with the clicks: in ChatGPT, open Plugins in the sidebar, search for Nimble, pick the one described as "Expert web search for agents" and install it; in Claude, open Customize, then Connectors, then Nimble, then Connect. Never send the user to nimbleway.com for this.
3. Ask with the question tool, with the options "I've connected Nimble" and "Not now". If the host has no question tool, end the message by asking them to reply "connected", and add nothing after that.

Never ask the user to paste an API key into the chat. When they confirm, check the connection again and go on without comment. If it is still not connected, say so in one line and ask again. If they pick "Not now", say the skill needs Nimble and stop. Show no research until Nimble is connected, not from your own search and not from memory.

### Run the agent

Do not comment on the connection check or on creating or reusing the agent. The first thing the user hears is step 2.

1. Create the agent from the template: `nimble_agents_create(template="monitor-supply-chain-risks", agent_name="monitor-supply-chain-risks")`. A 409 "already exists" means it was created before, so go on. If the template is not found, tell the user it is unavailable and stop. Do not substitute another template.
2. Tell the user once, in one line, what you are researching and how long it takes at the effort you will use: "Researching <the request in a few words, with any limits>. Expected to take <time>." The time is 10-30 seconds for low, 1-3 minutes for medium, 5-15 minutes for high and 15-30 minutes for x-high.
3. Start the run: `nimble_agents_run(agent_name="monitor-supply-chain-risks", input="<the input>", effort="<the effort the user asked for, otherwise medium>")`. Leave schema and skill to the template.
4. Poll with `nimble_agents_run_status` until the run finishes. On MCP each call waits up to about 45 seconds and returns "still running" if the run is not done: that is not an error, so call it again right away. Otherwise poll every 20-30 seconds. If a call fails with a transient error (timeout, server error, lost connection), retry only that call, once, and never send `nimble_agents_run` again. If starting the run fails with a transient error, check `nimble_agents_runs_list` for a run you already started before starting another. If a call fails again, say so and stop.
5. Keep track of how long the run has been going: the time since you started it or, on MCP, about 45 seconds per status call. When it passes the top of its range (30 seconds for low, 3 minutes for medium, 15 minutes for high, 30 minutes for x-high), write one line to the user saying it is taking longer than usual, but that this is OK and you are still waiting for the result, then keep polling.

With only the CLI, the same calls are under `nimble --client-source nimble-agent-skills agents` and `nimble --client-source nimble-agent-skills agents:runs`. Add `--client-source nimble-agent-skills` as a global flag before the subcommand on every call, as in `nimble --client-source nimble-agent-skills agents list`, and run `--help` for the other flags.

### Show the result

When the run finishes, get `nimble_agents_run_result` and write the result out in your message. The user cannot see tool output, so copy what matters into the chat. Do this even when the result is one row or empty: a short result is still a result. Never go straight to the next question.

- Start with one line saying what was found, for example how many events and which are still ongoing.
- Then the result in the shape that fits: a table for lists, people and events, one row each; short sections for briefs and memos; a field, value and source table for a single record. Show the whole list.
- Put each source next to the claim it supports, as a link.
- Use the agent's wording and numbers. Add nothing from your own knowledge, and show no raw JSON or field names.
- End with one line on what a deeper run may be able to find, such as empty fields or thin areas. If the run was already high, say what the sources did not cover.

If it finishes with an empty result, say so, show the sources it checked, and do not retry.

### Next steps

Write the result first, then, in the same turn, ask what to do next with the host's question tool:

- **Go deeper.** A high-effort run reads more sources and fills more fields. It is expected to take 5-15 minutes. Offer it only if the last run was below high, and start it only on a yes: `nimble_agents_run(agent_name="monitor-supply-chain-risks", input="<the same input>", effort="high")`. When it finishes, lead with what it added or corrected, then give the full result.
- **Check another supplier or route.** Ask the questions again, and keep the answers the user does not want to change.
- **Make it recurring.** As a scheduled task in the host, or as code that calls Nimble. For a scheduled task, set the time window to the time since the last run ("past week" for a weekly check), and show only events that were not in the last result or whose status changed. For code, the agent is saved as `monitor-supply-chain-risks`: give a short Python or TypeScript snippet that runs it by name.

## Pitfalls

- A port or region returns official notices (dredging, draft limits) beside the bigger news. They are real, but say which ones the source gives no effect for.
- An event at a parent, customer or competitor counts only when the source says it affects the subject. Keep that link in the wording.
- A supplier with little coverage may return one or two events. Say so: few reports is not proof of low risk.

## Rules

- Never invent values. Show missing fields as missing.
- Never print or log an API key.
- Status is what the source said on its date, not today's. Say so once when you show it.
