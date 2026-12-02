---
name: ecommerce-operations
description: "Coordinate store orders, shipping exceptions, returns and customer follow-ups through AIsa Connect. Use for daily ecommerce operations across the user’s store, fulfillment and support apps; not an automatic refund or pricing agent."
license: MIT
metadata:
  version: "0.1.0"
---

# Ecommerce Operations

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

Business owners, ecommerce operators and customer operations teams. Work with the app accounts the user selects for this task.

Before any task data operation, read
[references/connect-runtime.md](references/connect-runtime.md). First ask the app
question below for unresolved roles and wait for the user's choices. Then discover
those apps, reuse verified active connections and show real authorization links
for missing required connections. Ask the user to click and authorize their own
account; verify connection success, account identity and permissions before
continuing the original task. Installing this Skill alone does not connect apps.

## Ask which apps the user uses

Ask in the user's language, reusing any choices already supplied:

> Which store platform, shipping or tracking app, and customer-support app do you use? Which store and date range should I check, and where should I put the operations queue? Tell me only the tools relevant to this task.

Connect only the selected apps needed for the agreed scope. Apps below are
alternatives, not a mandatory bundle. If a required app is unsupported or remains
unconnected, ask whether to change scope; do not silently use another account or
sample data. After authorization, proceed to the workflow below and produce the
real result instead of stopping at setup.

## App roles

| App or category | Purpose |
|---|---|
| Shopify or WooCommerce | The chosen store’s orders, line items, fulfillment and customer records |
| AfterShip or another discovered tracking provider | Available shipment tracking, delivery updates and carrier exceptions |
| ShipStation, if needed | Inventory and purchase-order context through its available actions; do not assume it exposes shipment tracking |
| Zendesk; Gmail or another chosen support channel | Existing tickets, customer requests and conversation history |
| Klaviyo, Google Sheets or Slack, when needed | Read relevant customer-event context, organize the review queue or share approved updates |

## Establish the store and service rules

Resolve the store, date window, timezone and operational question: fulfillment,
delivery, returns, catalog changes or a combined queue. For “today”, state the
store-local date. Ask for the applicable shipping/return policy only when a
customer response or action depends on it. Do not connect an extra marketing
platform for an order check that does not need it.

## Reconcile orders before acting

1. Read orders and fulfillment lines in scope, then the corresponding shipment
   and support records. Match store/order IDs, line-item IDs and tracking IDs.
   One order can have split shipments, multiple parcels, partial refunds and
   exchanges; an order-wide status must not hide these differences.
2. Classify actionable exceptions: paid but not dispatched under the stated
   policy, missing tracking, an actual carrier exception, an unanswered customer
   question or an unresolved return request. Keep estimated delivery, a carrier
   scan and confirmed receipt distinct. A stale tracking feed alone does not
   establish a lost package. Include cancelled or already-resolved status when
   deciding whether any follow-up remains necessary.
3. Reconcile financial labels against their source: an order marked paid is not
   a second receipt when matched to its processor record. Separate discounts,
   taxes, shipping, captured amounts and refunded line quantities. Check prior
   support replies and prior refunds before proposing another response or refund.
4. Prepare a prioritized queue with order/line ID, customer issue, latest source,
   owner and proposed next step. Draft customer updates using the latest known
   tracking and actual policy; ask about missing facts instead of promising a
   replacement, refund or delivery date. A draft in chat is not a sent email.
5. Execute the user's concrete approved actions through discovered actions.
   Sending a reply, adjusting stock, changing a price, creating a replacement,
   cancelling an order and issuing a refund have separate effects. For a refund,
   show the exact order/transaction, currency, amount and prior-refund state;
   re-read immediately before execution and verify the processor/store result.
   Respect any existing dispute or policy limitation. Do not retry a transaction
   whose result is unknown until its final state is checked.
6. Close the loop in the chosen support thread or operations destination when
   authorized. Link each completed update to its returned record. If the app
   cannot perform the proposed write, deliver a ready-to-use queue or draft and
   mark it unexecuted; do not emulate fulfillment by altering an unrelated field.

## App notes

Re-discover the current action schemas before use.

- Shopify get_order takes id; WooCommerce get_order takes orderId. Shopify list
  pagination is first/after, while WooCommerce uses page/perPage.
- AfterShip get_tracking takes the tracking record id. Its list uses fields such
  as tracking_numbers (an array), created_at_min and order_id; do not silently
  camel-case them or replace arrays with strings. An order number, parcel
  tracking number and AfterShip record ID differ.
- Use AfterShip's discovered tracking actions for delivery evidence. The current
  ship_station actions cover inventory and purchase orders; do not use them as
  evidence of a carrier scan or a confirmed delivery.

## Deliverable

One operations queue grouped by fulfillment, delivery and returns, with exact order links, owners, source-backed customer drafts and verified completed actions. Include unresolved policy questions and unqueried coverage.

## Try it

“Check today’s store orders, shipment tracking and support tickets. First ask which apps I use, then help me handle delayed shipments and return requests. Show customer replies and any refund details before execution.”

## License

MIT — see [LICENSE](../LICENSE).
