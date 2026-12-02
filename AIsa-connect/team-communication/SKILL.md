---
name: team-communication
description: "Bring selected team conversations, email and project updates into a decision digest and follow-up queue through AIsa Connect. Use for unanswered requests, cross-channel handoffs and team updates; not recording a meeting or reading every workspace."
license: MIT
metadata:
  version: "0.1.0"
---

# Team Communication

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

Business owners, team leads and internal operations or IT coordinators. Work with the app accounts the user selects for this task.

Before any task data operation, read
[references/connect-runtime.md](references/connect-runtime.md). First ask the app
question below for unresolved roles and wait for the user's choices. Then discover
those apps, reuse verified active connections and show real authorization links
for missing required connections. Ask the user to click and authorize their own
account; verify connection success, account identity and permissions before
continuing the original task. Installing this Skill alone does not connect apps.

## Ask which apps the user uses

Ask in the user's language, reusing any choices already supplied:

> Where does this team communicate, and which project or document app holds the supporting context? Which channels, inbox or workspace should I include, and should the result stay here or go to a particular team destination?

Connect only the selected apps needed for the agreed scope. Apps below are
alternatives, not a mandatory bundle. If a required app is unsupported or remains
unconnected, ask whether to change scope; do not silently use another account or
sample data. After authorization, proceed to the workflow below and produce the
real result instead of stopping at setup.

## App roles

| App or category | Purpose |
|---|---|
| Slack or Microsoft Teams | Selected channels, threads, mentions and approved replies |
| Gmail or the user’s chosen mail app, if needed | Relevant work threads and unresolved requests |
| Notion or Google Docs | Decisions, source documents and the selected digest destination |
| Asana, ClickUp or another chosen project tracker | Verify owners, task status and promised next steps |

## Choose the conversation boundary

Resolve the team, source channels or threads, date range and intended audience.
For an unspecified catch-up, state a last-24-hour window. Do not infer permission
to inspect private DMs, unrelated channels or all employee email. Reuse a known
team digest format and destination instead of creating a second knowledge base.

## Turn conversations into accountable follow-through

1. Read messages and linked project context in the agreed scope. Fetch the
   relevant parent thread where a short reply depends on earlier discussion.
   Retain message IDs, timestamps and returned permalinks; group cross-posted
   updates without losing the original source or double counting the request.
2. Separate confirmed decisions, proposals, unanswered questions and action
   requests. A person mentioned in a message is not necessarily the action owner.
   Distinguish an acknowledgement from resolution, and an automated notification
   from a new human commitment. Mark uncertain owners or due dates as unresolved.
3. Reconcile claimed status with the selected project record or decision document.
   If chat says “done” but the linked task is still open, show both and ask for
   clarification rather than silently changing either. Surface the few requests
   that need attention, grouped by project and responsible person where known.
4. Draft concise replies in the original conversation's tone and a team digest
   with decisions, blockers and next steps. Preserve the audience's access:
   summarize the minimum necessary context and do not paste a private discussion
   into a public channel. Confirm an ambiguous destination before sending.
5. If posting or replying is part of the user's request, recheck recent thread
   activity, recipients and existing messages, then send the agreed content using
   a supported action and verify its message ID/link. Preserve thread context.
   Otherwise keep the digest and replies as drafts. Do not mark messages read,
   close tasks, invite a bot or install recurring monitoring merely to summarize.

## App notes

Re-discover the current action schemas before use.

- Slack search_messages requires query and uses count/page or cursor. get_thread
  requires channelId and threadTs; preserve the parent thread identifier rather
  than substituting a message body or a generic id.
- Notion search uses pageSize/startCursor, and retrieve_page_markdown requires
  pageId. Some Notion update actions are classified as destructive: inspect the
  actual metadata and the requested edit before treating a digest save as safe.
- A Google Docs or project link in a message is not itself fetched context.
  Discover and authorize the selected supporting app before reading it.

## Deliverable

A source-linked team digest plus a follow-up queue: decision/request, owner or owner-needed, due date or date-needed, context, proposed reply and state. Identify where a sent update actually went and which questions remain open.

## Try it

“Catch me up on the launch team’s decisions and unanswered questions. Ask which chat and project apps I use, then prepare a short update and replies for me to review.”

## License

MIT — see [LICENSE](../LICENSE).
