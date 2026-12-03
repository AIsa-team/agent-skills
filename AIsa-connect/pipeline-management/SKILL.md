---
name: pipeline-management
description: "Analyze deal stages, recent activity, stalled opportunities and next steps through AIsa Connect. Use for source-linked sales pipeline reviews and specifically requested deal follow-ups; keep contact deduplication and field cleanup in CRM Automation."
license: MIT
metadata:
  version: "0.1.0"
---

# Pipeline Management

<!-- aisa-rules:start -->
## AIsa agent rules (shared)

<!-- Generated from _shared/aisa-rules.md by scripts/sync_shared_rules.py. Do not edit this block in place. -->

These rules apply to every AIsa-backed skill and are copied from https://aisa.one/llms.txt, the single authoritative agent rule source. When this block and the rest of this skill disagree, follow this block.

### Connect (MCP first)

Pick the first option that applies. Run the command yourself; the user only approves the browser sign-in.

- **A. Your client supports remote MCP and can open a browser (default).** Add a remote MCP server named `AIsa` with URL `https://mcp.aisa.one/mcp` (Streamable HTTP), using your client's own command or config file. Auth: browser OAuth, no key needed. In a chat app (Claude, ChatGPT), the user adds it as a custom connector in settings. Adding the server does not always start sign-in. If no sign-in window opens, start it from the client's own MCP authentication entry (a menu, command, or connector button); if only the user can reach that entry, tell them where it is. Sign-in is the slow step, not the API. Before it starts, tell the user in one line that an AIsa sign-in window or card is about to open and to click **Allow** (one click if the browser is already signed in to AIsa). Do not call step 2 until the user says sign-in is done or the AIsa tools appear; calling it earlier only returns 401, so do not retry in a loop. If the client must restart to load the server, tell the user and wait. If you cannot add the connector yourself (sandbox, permission denied), give the user the server name and URL above and wait. Do not fall back to another method.
- **B. Your client supports remote MCP but has no browser (CI, SSH, container).** Same endpoint, with the header `Authorization: Bearer $AISA_API_KEY` set in your client's MCP config instead of browser sign-in. If `AISA_API_KEY` is not set, ask the user to create a key at https://console.aisa.one/api-keys and set it in the environment; never ask them to paste it into chat. Never print, log, or commit the key.
- **C. The client has no MCP support.** Use the CLI: `npm install -g @aisa-one/cli && aisa login` (Node.js 18+). Guide: https://aisa.one/docs/get-started/cli.md
- **D. Calling AIsa over HTTP from your own code.** LLMs, OpenAI-compatible: `https://api.aisa.one/v1` (Gemini GenerateContent: `https://api.aisa.one/v1beta`). Data APIs: `https://api.aisa.one/apis/v1`. Auth: `Authorization: Bearer $AISA_API_KEY`. Exact paths and schemas: https://aisa.one/docs/api-reference

Direct HTTP (D) is a gated fallback, not the default. Gate (https://aisa.one/docs/get-started/cli.md#direct-http-fallback): "CLI and MCP are both unavailable, HTTP requests are supported, and a valid existing AIsa API key is already available." The curl and script examples in this skill exist for that fallback; when a connection exists, run the same operation through MCP (`search` → `batch_get_schema` → `batch_quote` → `batch_use`) or the CLI (`aisa search` → `aisa schema` → `aisa quote` → `aisa call`). Take tool names and arguments from `search` or `batch_get_schema`. Never invent them.

### Verify (step 2)

Make one free authenticated call on the interface you connected:

- MCP (A, B): call `account` (no arguments). If it is not in the tool list, call `use` with `{"operation_id": "account"}` instead. Returns the key, balance, and usage.
- CLI (C): `aisa balance`. (`aisa whoami` is local only and does not count.)
- HTTP (D): `GET https://api.aisa.one/v1/models` with the Bearer header returns 200.

AIsa is connected only when this call succeeds. A tool list or a 401 response does not count.

### Spending (approval before paid calls)

- Free: docs, `GET /v1/models`, MCP `search`, `list_categories`, `batch_get_schema`, `batch_quote`, `account`, and CLI `aisa search`, `aisa schema`, `aisa quote`, `aisa balance`.
- Quote the exact calls before running them: MCP `batch_quote`, CLI `aisa quote --json`. Run only what you quoted; re-quote if the tools or arguments change. Neither `batch_use` nor `aisa call` takes a price cap.
- If the quote reports `auto_execute_eligible: true` (a small total), run it without asking, unless the user set a tighter limit or asked only for a quote.
- Otherwise, before the first such call, tell the user in one message what you plan to call, the quoted price, and a total budget for the task in USD. Wait for approval, then run calls within that budget without asking again. Ask again only if the task changes or the next call would exceed the remaining budget.
- For operations billed by rows or credits, also set the operation's own limit (for example `limit`) so the cost stays bounded.
- Do not retry a failed paid call without telling the user.
- Direct HTTP (D) follows the stricter rule at https://aisa.one/docs/get-started/cli.md#direct-http-fallback: read the endpoint's reference and published pricing first; state the exact endpoint and scope, formula or rate, and documented maximum USD exposure; then wait for a separate user message explicitly approving that scope and cap. Do not make paid calls to test availability. Docs, `/v1/models`, and capability or MCP discovery are allowed before approval.

### Cost accounting

The settled cost of a direct HTTP call is reported by the response header `X-AISA-Customer-Cost-Micros-USD` (integer micro-USD; 1 USD = 1,000,000 micro-USD), or by a successful native Tool result's `customer_cost_micros_usd`. Missing cost metadata means unknown, not free. Response bodies do not carry `usage.cost` or `usage.credits_remaining`; do not report those fields as the charge. Reference: https://aisa.one/docs/guides/pricing

### Errors

- `401`: not signed in or invalid key. Redo Connect option A (step 1A in llms.txt) or check the key.
- `402`: low balance, or the operation requires the Go-to-Market plan. The response says which and where to resolve it. Tell the user which one it is (top up the balance, or subscribe to the plan) with the link from the response; do not retry.
- `429`: rate limited. Wait and retry with backoff. Details: https://aisa.one/docs/api-reference/rate-limits
<!-- aisa-rules:end -->

Sales reps, sales managers, RevOps and business owners. Work with the app accounts the user selects for this task.

Before any task data operation, read
[references/connect-runtime.md](references/connect-runtime.md). First ask the app
question below for unresolved roles and wait for the user's choices. Then discover
those apps, reuse verified active connections and show real authorization links
for missing required connections. Ask the user to click and authorize their own
account; verify connection success, account identity and permissions before
continuing the original task. Installing this Skill alone does not connect apps.

## Ask which apps the user uses

Ask in the user's language, reusing any choices already supplied:

> Which CRM is your source of truth, and which email or calendar app holds the sales activity you want included? Which rep, team or pipeline and period should I review? Where should the result go?

Connect only the selected apps needed for the agreed scope. Apps below are
alternatives, not a mandatory bundle. If a required app is unsupported or remains
unconnected, ask whether to change scope; do not silently use another account or
sample data. After authorization, proceed to the workflow below and produce the
real result instead of stopping at setup.

## App roles

| App or category | Purpose |
|---|---|
| HubSpot, Salesforce or Pipedrive | One chosen sales pipeline and its live stage definitions, owners and opportunity records |
| Gmail or the selected mail app | Relevant customer conversations and actual follow-up history |
| Google Calendar or the chosen calendar | Upcoming meetings and confirmed next commitments |
| Google Sheets, Notion or Slack | Existing review format or an approved sales handoff |

## Establish the sales scope

Resolve CRM tenant, pipeline, owner/team and close-date or activity period.
Read the CRM's actual stage schema and relevant fields before categorizing
records. An empty personal scope is a reason to clarify, not to read another
rep's pipeline. Use the team's inactivity threshold when known; otherwise state
a provisional threshold and let the user tune it.

## Explain what is moving and what is stuck

1. Read open opportunities and the selected supporting activity. Retain deal
   ID/link, amount/currency, stage, owner, close date, next action and activity
   coverage. Retrieve stage history only if available. A record's creation age
   is not its age in the current stage; label which measure is used.
2. Roll up deal counts and amounts by the organization's stages, separately by
   currency. Keep total open value, weighted pipeline, bookings and cash collected
   distinct. Use probabilities only when the CRM or user supplies their meaning.
   Compute coverage only against a provided, compatible target and period.
   Do not substitute a generic coverage multiple or forecast as established fact.
3. Flag past close dates, missing next steps, confirmed inactivity and dependencies
   visible in the actual conversation. Missing activity retrieval is not proof
   that no contact happened. Check for a reply, meeting or logged action before
   calling a deal stale. Explain risk using evidence rather than invented scores.
4. Prioritize deal-specific actions with an owner, reason and suggested timing.
   Draft follow-ups from the actual account context, and identify what needs the
   user’s judgment. Do not advance a stage because an email sounded positive or
   assume that a calendar meeting is a won opportunity.
5. Carry out requested CRM updates or messages only for the selected deals and
   known recipients. Show proposed field values when approval is needed; reuse
   a concrete approval already given. Recheck records and recent replies before
   executing, verify the result and retain its link. Do not silently update
   amounts, consent or stage while producing a read-only pipeline review.

## App notes

Re-discover the current action schemas before use.

- HubSpot search_deals supports properties, filterGroups, limit and after;
  get_deal requires recordId, not dealId. list_properties needs objectType.
  Resolve the selected pipeline's real fields before applying stage filters.
- Gmail search_threads requires query and uses maxResults. Calendar list_events
  uses calendarId, timeMin/timeMax, maxResults and pageToken; do not pass the
  CRM's pagination or date fields into those tools.
- Available CRM properties and history may vary. Do not equate an absent field
  or unqueried email thread with no sales activity.

## Deliverable

A dated pipeline snapshot, by-stage totals and a prioritized opportunity table with risk evidence, owner, next step and deal link. Include activity/field coverage, optional agreed follow-up drafts and a verified action ledger.

## Try it

“Review my open pipeline and highlight deals that have gone quiet or lack a next step. Ask which CRM and sales communication apps I use; draft the next actions before changing records or sending follow-ups.”

## License

MIT — see [LICENSE](../LICENSE).
