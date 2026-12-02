---
name: manage-location-reviews
description: "Analyze public Google Maps reviews by location or triage unanswered reviews on connected Google Business Profiles and Facebook Pages. Draft responses and send selected replies with authorization."
license: MIT
metadata:
  version: "1.1.0"
---

# Manage location reviews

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

## Analyze public location reviews

For public research, resolve each named place against its address and city, then use its stable place identifier in a public Google Maps review read. Check the returned sort order before labeling a page as newest. Record the date range, sample size, and number of reviews with written feedback. Summarize ratings across the full sample and count distinct written reviews for each theme. Link representative reviews, preserve attribution for secondhand claims, and disclose incomplete coverage.

Public reviews can support a reply draft. An omitted owner response does not establish the state of the business inbox. Use the connected workflow when the user requests an unanswered queue or wants to send a response.

## Build the connected location queue

Resolve the selected locations or Pages to connected accounts. Fetch **List reviews** with appropriate account/profile filters, `hasReply=false` for an unanswered queue, and bounded pages. To characterize all reviews, fetch that population separately and label it. Keep the complete review ID, platform, account ID and returned location ID/name. A Google account can span locations. For Facebook use the Page as the grouping unit unless a verified business mapping gives a more specific location.

Retain review date, observed rating or recommendation, existing reply and issue. Deduplicate on platform, account and review ID. Show urgent individual cases separately from recurring themes. Count distinct reviews and locations per theme and include representative evidence. Preserve missing ratings, and disclose cached, truncated, skipped or failed accounts and incomplete pages. Rankings drawn from unanswered reviews describe the backlog only.

## Respond and reconcile

Draft a location-specific reply using the actual complaint or compliment. Flag policy or compensation decisions for the business. The queue should show location, review ID/link, urgency, proposed owner, draft and current reply state.

When sending is requested, confirm the selected review, account and exact response. Recheck for an existing reply to avoid overwriting a colleague. **Reply to review** takes the original `reviewId`, `accountId` and `message`. Pass a full Google resource name intact as a path argument through the selected tool; in a direct URL it is one encoded parameter. Preserve an idempotency key for the same reply when supported. After an ambiguous failure re-read before retrying; a missing reply from a cached list is inconclusive. Report the actual receipt or unresolved delivery state for each action.

## Operation references

- [List connected accounts](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_accounts)
- [List reviews](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_inbox_reviews)
- [Reply to review](https://aisa.one/docs/api-reference/aisa-social/post_aisa_social_apis_v1_social_inbox_reviews_rev_d03901)
