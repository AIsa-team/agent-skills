---
name: project-management
description: "Review project tasks, milestones, dependencies and delivery risks through AIsa Connect. Use to find blockers, plan a recovery sequence and carry out scoped task updates in the user’s tracker; not a general business weekly report."
license: MIT
metadata:
  version: "0.1.0"
---

# Project Management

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

Business owners, project leads and engineering delivery teams. Work with the app accounts the user selects for this task.

Before any task data operation, read
[references/connect-runtime.md](references/connect-runtime.md). First ask the app
question below for unresolved roles and wait for the user's choices. Then discover
those apps, reuse verified active connections and show real authorization links
for missing required connections. Ask the user to click and authorize their own
account; verify connection success, account identity and permissions before
continuing the original task. Installing this Skill alone does not connect apps.

## Ask which apps the user uses

Ask in the user's language, reusing any choices already supplied:

> Which app holds this project’s tasks and milestones, where are the supporting documents, and how does the team coordinate? Which project or board should I use, and where should I save the plan?

Connect only the selected apps needed for the agreed scope. Apps below are
alternatives, not a mandatory bundle. If a required app is unsupported or remains
unconnected, ask whether to change scope; do not silently use another account or
sample data. After authorization, proceed to the workflow below and produce the
real result instead of stopping at setup.

## App roles

| App or category | Purpose |
|---|---|
| Asana, ClickUp or Jira | Selected project tasks, actual statuses, owners, milestones and dependencies available through discovered actions |
| Notion or Google Drive | Scope, requirements, decisions and the existing project plan |
| Slack or Microsoft Teams, when relevant | Blocker discussions and approved team handoffs |
| Google Calendar, if needed | Confirmed milestones or agreed coordination windows |

## Define the delivery question

Resolve the project/board, target milestone, timezone and review horizon. Use
actual tracker statuses and custom fields. Distinguish this project's plan from
an entire portfolio, and ask before reconciling multiple boards. Reuse an
existing milestone baseline when supplied rather than inventing a new schedule.

## Build a grounded project plan

1. Read scoped tasks, subtasks, milestone dates, assignments and dependency links,
   plus the relevant requirements and recent decisions. Preserve record IDs and
   updated times. A task listed on two boards is still one task if it has the
   same source ID; title similarity alone is not enough to merge it.
2. Identify overdue work, blocked prerequisites, missing owners and unresolved
   decisions. Check the team's completion definition: a checked subtask does not
   establish completion of its parent. Treat unqueried work as unknown, not
   complete. Flag contradictory dates or cycles in dependencies explicitly.
3. Trace how a blocker affects the target milestone. Show the actual dependency
   chain. Do not call it a critical path or calculate a completion forecast when
   durations, calendars or dependency coverage are missing. State the missing
   assumptions; ask for them only when needed to make the requested decision.
4. Propose a practical recovery sequence: unblock the prerequisite, confirm a
   responsible person, then revise dependent tasks where justified. Preserve
   externally committed dates as constraints unless the user asks to change
   them. Suggest scope/date options rather than manufacturing availability.
5. Present task changes with record link, current and proposed values, rationale,
   dependencies and affected owners. Execute the concrete requested changes,
   re-reading affected records and respecting the tracker’s supported dependency
   and status operations. Do not fabricate a relationship with a misleading
   text field or modify an already-updated task from an old snapshot.
6. Verify changed assignments/dates and the resulting dependency state, then
   deliver the authorized handoff in the existing project destination. A plan
   saved to Notion is not an updated task board. Do not create recurring status
   jobs or notify the whole team without that scope.

## App notes

Re-discover the current action schemas before use.

- Asana list_project_tasks requires projectId, and list_task_dependencies
  requires taskId. Discover the selected workspace/project and actual tasks;
  the relevant lists use limit/cursor.
- ClickUp list_list_tasks requires listId and paginates with page. Its
  add_dependency action accepts taskId and a supported dependency direction;
  discover and verify both task IDs and the intended direction before writing.
- Do not substitute an unrelated app for a tracker absent from the live catalog.
  A catalog app entry alone does not prove dependency or milestone coverage.

## Deliverable

A project health summary, dependency/blocker table and sequenced action plan with task links, owners and dates. Include a before/after change queue and confirmed task updates, with unsupported or unresolved actions clearly separate.

## Try it

“Review our launch project for overdue work and blocked dependencies. Ask which tracker and document apps we use, then propose a recovery plan and show the task updates before applying them.”

## License

MIT — see [LICENSE](../LICENSE).
