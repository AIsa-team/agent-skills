---
name: supply-chain-management
description: "Review inventory, supplier deliveries and purchasing needs through AIsa Connect. Use for shortage checks, replenishment plans, overdue purchase orders and supplier follow-ups across the user’s selected store, ERP and team tools."
license: MIT
metadata:
  version: "0.1.0"
---

# Supply Chain Management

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

Business owners, inventory managers and purchasing teams. Work with the app accounts the user selects for this task.

Before any task data operation, read
[references/connect-runtime.md](references/connect-runtime.md). First ask the app
question below for unresolved roles and wait for the user's choices. Then discover
those apps, reuse verified active connections and show real authorization links
for missing required connections. Ask the user to click and authorize their own
account; verify connection success, account identity and permissions before
continuing the original task. Installing this Skill alone does not connect apps.

## Ask which apps the user uses

Ask in the user's language, reusing any choices already supplied:

> Which apps do you use for stock and sales, supplier or purchase-order records, and supplier communication? Which warehouse or store should I use, and where would you like the plan? You can leave out roles you do not need.

Connect only the selected apps needed for the agreed scope. Apps below are
alternatives, not a mandatory bundle. If a required app is unsupported or remains
unconnected, ask whether to change scope; do not silently use another account or
sample data. After authorization, proceed to the workflow below and produce the
real result instead of stopping at setup.

## App roles

| App or category | Purpose |
|---|---|
| Shopify; an inventory/ERP alternative such as NetSuite or Odoo | SKU-level stock, locations, sales and incoming orders |
| ShipStation or the user's discovered purchasing system | Available purchase-order records and inbound evidence; retrieve supplier and unit-cost fields only when the selected action returns them |
| Airtable or Google Sheets | Supplier tables, stock counts or a reviewable purchasing checklist |
| Gmail, Slack or the team’s chosen communication app | Supplier ETA evidence and the approved purchasing handoff |

## Set the planning boundary

Resolve the selected store/warehouse, SKUs, as-of time, planning horizon and
stock definitions. For a general near-term review, state a two-week horizon;
ask for supplier lead times or reorder policies only where they affect a buy
recommendation. Reuse the user's existing minimums and safety-stock rules.
A request to review supply does not authorize a purchase or supplier email.

## Build the replenishment decision

1. Read current stock, dated sales, open commitments, inbound quantities and
   supplier delivery updates. Join by SKU, location, purchase order and line ID;
   do not join different variants or warehouses by product title. Preserve each
   quantity's timestamp. A snapshot of physical stock is not automatically
   sellable stock: determine whether reservations are already deducted before
   subtracting them again.
2. Compare recent and longer-window sales velocity when reliable history exists.
   Show the windows and units/day; flag bulk orders, returns and stockout periods
   that distort demand. Zero sales while unavailable does not establish zero
   demand. Do not invent seasonality or a stockout date for new or unreliable
   history. Keep slow/zero-moving inventory separate from reorder candidates.
3. Compare days of usable cover with actual lead time, safety stock and confirmed
   inbound arrival dates. Separate an order with an unknown ETA from one already
   late. Incoming stock arriving after a likely shortage does not resolve the
   earlier gap. Show overdue purchase orders and contradictory supplier updates.
4. For each justified reorder, show the demand rate, policy/horizon, usable stock,
   eligible inbound, minimum order and pack-size rounding. Subtract usable inbound
   before recommending another order. State missing cost or lead-time inputs;
   provide a conditional plan rather than manufacturing a quantity or amount.
   Keep currencies and supplier totals separate.
5. Prepare supplier follow-up drafts for unresolved ETAs and a replenishment
   queue with owner, needed-by date, quantity, cost basis and source links.
   Prioritize lost-service risk and the user's constraints, not a generic score.
6. Apply purchasing or communication actions only within the requested scope.
   Before an approved purchase request or PO, recheck stock, open orders and
   existing requests to avoid double ordering. Creating an ERP record, emailing
   a supplier, approving a purchase and paying an invoice are different actions;
   report only what the supported action actually completed. Never treat approval
   of a plan as permission to move money.

## App notes

Re-discover the current action schemas before use.

- Shopify lists use first/after/query, not limit/cursor. Inventory quantities
  require both inventoryItemId and locationId; discover variants, inventory items
  and locations before reading stock. Do not join variant and inventory IDs.
- ShipStation's app key is ship_station. Its purchase-order list uses pageSize
  and cursor; its inventory list uses limit. The available actions do not imply
  supplier-master data, PO creation, payments or shipment tracking.
- Inspect current app availability and authTypes for a user-selected ERP.
  Do not hardcode a QuickBooks Online action or a click-to-authorize flow when
  neither is returned by discovery.

## Deliverable

A dated shortage and delivery-risk table, a justified reorder queue, slow-moving stock notes, supplier message drafts and an action ledger for any records actually created or changed. Each line has a SKU/location, source and explicit missing inputs.

## Try it

“Review the next two weeks of supply for my main store. Ask which inventory, purchasing and email apps I use, check for stock gaps and late suppliers, and prepare replenishment suggestions before placing any orders.”

## License

MIT — see [LICENSE](../LICENSE).
