---
name: recruiting
description: "Coordinate recruiting records, interview logistics and candidate follow-ups through AIsa Connect. Use for ATS status summaries, scheduling gaps and human-reviewed hiring handoffs; not automated candidate ranking, rejection or hiring decisions."
license: MIT
metadata:
  version: "0.1.0"
---

# Recruiting Automation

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

HR teams, recruiters, hiring coordinators and business owners. Work with the app accounts the user selects for this task.

Before any task data operation, read
[references/connect-runtime.md](references/connect-runtime.md). First ask the app
question below for unresolved roles and wait for the user's choices. Then discover
those apps, reuse verified active connections and show real authorization links
for missing required connections. Ask the user to click and authorize their own
account; verify connection success, account identity and permissions before
continuing the original task. Installing this Skill alone does not connect apps.

## Ask which apps the user uses

Ask in the user's language, reusing any choices already supplied:

> Which ATS holds the applications for these roles, which calendars and email app handle interviews, and where does the hiring team coordinate? Which roles and hiring workspace should I include, and who should receive the summary?

Connect only the selected apps needed for the agreed scope. Apps below are
alternatives, not a mandatory bundle. If a required app is unsupported or remains
unconnected, ask whether to change scope; do not silently use another account or
sample data. After authorization, proceed to the workflow below and produce the
real result instead of stopping at setup.

## App roles

| App or category | Purpose |
|---|---|
| Greenhouse or Workable | Available jobs and candidates; Greenhouse also exposes application reads. Discover stage/history coverage rather than assuming both ATSs expose the same records |
| Google Calendar or Calendly | Relevant interviewer availability and supported interview scheduling |
| Gmail or another selected mail app | Candidate correspondence and approved interview invitations |
| Slack, Notion or Google Drive | The team’s interview plan, limited-access handoff and approved coordination updates |

## Limit the task to hiring coordination

Resolve the requisition/job IDs, ATS tenant, coordination period, timezone and
authorized audience. Confirm the interview plan and intended panel when needed.
Use the ATS's actual stages, not a universal funnel. This Skill organizes records
and logistics; the hiring team makes selection, ranking, compensation and offer
decisions. Do not infer a decision from an interview note or a calendar event.

## Keep the recruiting handoff moving

Check the selected ATS's actual action catalog. Current Workable actions do not
include interview scheduling or stage updates; use the selected calendar/mail
tools for supported coordination. Greenhouse candidate notes are separate from
application status changes. Do not promise an ATS update without that action.

1. Read scoped roles, applications and interview updates. Identify a candidate
   application by its application and role IDs, not just the person: one person
   may apply to several jobs. Retain timestamps and returned record links.
   Do not retrieve unrelated applicant profiles or expose entire resumes where
   a scheduling summary is enough.
2. Surface administrative gaps: missing interviewer availability, an unanswered
   scheduling question, a stated interview deadline approaching or a missing
   debrief. Mark facts not supplied by the ATS as unknown. Avoid inferring candidate
   quality or suitability from activity delays, communication style or personal
   characteristics. Do not produce automated candidate scores or rejection lists.
3. Check relevant calendar availability and approved panel requirements. Convert
   times with IANA zones and account for daylight saving, duration, buffers and
   actual conflicts. Read only calendar detail needed for this job; share busy
   windows rather than private event titles. A free slot is a proposal until
   the calendar write succeeds and invitations are verified.
4. Prepare candidate messages and team handoffs using the agreed job and interview
   plan. Show the candidate recipient, interviewers, role, time/timezone, meeting
   details and purpose. Do not include confidential evaluations in invitations.
   Missing meeting-link creation becomes a stated requirement, not a fake URL.
5. Execute the concrete approved invitations, scheduling or administrative updates
   only through discovered authorized actions. Recheck availability and existing
   events immediately before a booking. Do not change ATS selection stages,
   issue offers or send rejections without a specific human decision and a
   corresponding separate request; unsupported actions remain proposals.
6. Verify created events, actual attendees, messages and notes. Keep delivered
   invites distinct from candidate acceptance. If only part of a multi-app
   handoff succeeded, report the state and reuse existing event/message IDs
   when resuming instead of booking again.

## App notes

Re-discover the current action schemas before use.

- Greenhouse list_applications filters by jobId/candidateId and uses
  page/perPage. Workable list_candidates uses shortcode for the job filter and
  limit/since_id/max_id; do not pass Greenhouse application fields into it.
- Calendar free_busy_query and find_free_slots require items containing the
  selected calendar IDs. Discover the IDs, then pass the actual time window;
  do not assume a generic calendarId field is accepted by these actions. Do not
  send empty items or omit the task's time window just because a schema allows it.
- Greenhouse add_candidate_note requires candidateId, onBehalfOfUserId, body and
  visibility. Verify the authorized ATS user and audience, never invent the user
  ID. A note does not change an application stage or schedule an interview.

## Deliverable

A limited-access recruiting coordination summary by role, missing scheduling details, proposed interview slots, candidate message drafts and verified events/updates. Keep hiring decisions with the team and record incomplete actions.

## Try it

“Help coordinate interviews for our open roles. Ask which ATS, calendar and email apps we use. Find missing scheduling information and prepare invitations and the hiring-team handoff for review; do not rank or reject applicants.”

## License

MIT — see [LICENSE](../LICENSE).
