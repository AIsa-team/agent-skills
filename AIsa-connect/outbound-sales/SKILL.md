---
name: outbound-sales
description: "Research target accounts, reconcile CRM history and prepare personalized prospect outreach through AIsa Connect and AIsa research tools. Use for bounded outbound prospecting and approved follow-ups, not marketing campaign enrollment or indiscriminate bulk email."
license: MIT
metadata:
  version: "0.1.0"
---

# Outbound Sales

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

Sales reps, founders and outbound or business development teams. Work with the app accounts the user selects for this task.

Before any task data operation, read
[references/connect-runtime.md](references/connect-runtime.md). First ask the app
question below for unresolved roles and wait for the user's choices. Then discover
those apps, reuse verified active connections and show real authorization links
for missing required connections. Ask the user to click and authorize their own
account; verify connection success, account identity and permissions before
continuing the original task. Installing this Skill alone does not connect apps.

## Ask which apps the user uses

Ask in the user's language, reusing any choices already supplied:

> Which CRM tracks your accounts, where do you research prospects, and which mailbox or outreach app should be used? You can use AIsa’s built-in research without connecting a research account. Who is the target customer, and where should the shortlist go?

Connect only the selected apps needed for the agreed scope. Apps below are
alternatives, not a mandatory bundle. If a required app is unsupported or remains
unconnected, ask whether to change scope; do not silently use another account or
sample data. After authorization, proceed to the workflow below and produce the
real result instead of stopping at setup.

## App roles

| App or category | Purpose |
|---|---|
| HubSpot, Salesforce or Pipedrive | Existing customers, account owners, prior contact and do-not-contact context |
| Apollo; AIsa company and people data as an alternative | Relevant companies and contacts with provenance, within the agreed research scope |
| Gmail or the chosen outreach platform | Draft, send and follow up only through available authorized actions |
| Google Sheets or Notion; Slack when requested | A reviewed shortlist, outreach drafts and approved owner handoff |

## Agree on a bounded outreach brief

Resolve the offer, target account/role criteria, geography, exclusions and desired
batch size. Reuse a clear user brief instead of asking for it twice. If no batch
size is given, propose a small first batch before data retrieval; quote the
specific research calls under the shared rules. Ask which CRM and mailbox the
user actually wants; an existing Gmail connection is not permission to send.

## Research before personalizing

1. Check CRM history and suppression/do-not-contact information for scoped target
   accounts. Exclude existing customers or active conversations unless the user
   explicitly includes them. Deduplicate by stable company/contact identifiers
   and normalized address where appropriate; a shared domain is not a person.
2. Research companies and relevant roles using selected tools. Built-in public
   research does not need a personal app authorization. Keep sources and dates
   for company signals and contact details. Distinguish verified, inferred,
   missing and outdated contact information. Do not guess an email pattern and
   present it as a discovered address or “verified” contact.
3. Produce a concise account shortlist with fit evidence and specific relevance
   to the user's offer. A funding event or hiring signal is a fact only when the
   source supports it; it is not proof of budget or intent to buy. Explain weak
   fits and unresolved contacts instead of padding the requested count.
4. Draft an opening, a clear value statement and a low-friction next step for each
   approved contact. Personalize from relevant professional facts, not sensitive
   personal inferences, fabricated familiarity or invented product results.
   A follow-up should add context and stop when an actual reply makes it obsolete.
5. Before requested sends, verify sender account, recipient, complete content,
   exclusions and latest conversation. Sending a reviewed single message does
   not authorize a campaign, sequence enrollment or arbitrary future sends.
   Use only discovered draft/send actions; if unavailable, return paste-ready
   drafts. Respect opt-outs and existing suppression rules rather than looking
   for a different account or channel to bypass them.
6. Verify each created draft, sent message and specifically requested CRM update.
   Record the relevant target and provider message/record ID. On an ambiguous
   send result, look up the message before retrying; do not send the same email
   again merely because the first request timed out.

## App notes

Re-discover the current action schemas before use.

- Apollo search_people and search_organizations use page/perPage and different
  filters. search_contacts searches the selected account's contacts; it is not a
  substitute for discovering people outside that CRM.
- Use only the exact discovered location/title/domain filters. A schema-valid
  filter does not guarantee that the provider returns a verified work email.
  Inspect returned verification and coverage instead of generating addresses.
- Gmail create_draft requires to, subject and body and is a write. Saving a draft
  is distinct from sending it, enrolling a sequence or modifying CRM records.

## Deliverable

A source-backed target list, CRM/exclusion check, personalized email and follow-up drafts, unresolved contact details and a per-contact action state. Include actual send/draft IDs only when verified.

## Try it

“Help me reach a small batch of companies that fit my product. First ask which CRM and outreach apps I use and who I want to contact. Check prior contact, research the accounts and prepare personalized messages for review.”

## License

MIT — see [LICENSE](../LICENSE).
