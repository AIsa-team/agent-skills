---
name: publish-social-posts
description: "Publish or schedule approved social content to specified connected accounts. Validate each target, track delivery, and return per-account receipts or actionable failures for immediate and scheduled posts."
license: MIT
metadata:
  version: "1.0.1"
---

# Publish or schedule approved social posts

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

## Bind the publication to the user's request

Resolve the profile and destination account IDs, final copy, media, and platform overrides. For a schedule, resolve the date, local time, and IANA time zone, including any daylight-saving ambiguity. For queue placement, obtain the exact slot. Return a preview if the user requests one or any required field is unresolved.

Validate the publication payload and quote the exact call. For an update, first read the existing draft and use its post ID. For a retry, reconcile the post and determine the exact failed accounts the operation will retry.

**Immediately before Create a post, Update a post, or Retry failed platforms**, present the final plan for explicit approval. Give one row per destination with the operation, profile, platform, account name and `accountId`, existing post ID when applicable, exact final text, media IDs or URLs in order, platform overrides, and either “publish now” or the exact scheduled date, time and zone. A single approval may cover all identified rows. Submit only the rows the user explicitly approves, with the values shown. If the API would also retry an unapproved account, stop. If any bound value changes during validation, refresh or reconciliation, present the revised plan and obtain fresh approval for the affected rows before writing.

Use **Create a post** for new content, with `publishNow=true` or `scheduledFor` and `timezone` as applicable. Preserve the same idempotency key for the same create intent when the interface exposes it. Use **Update a post** on the approved existing draft to prevent duplicate delivery.

## Reconcile each destination

Capture the AIsa post ID immediately. Accepted, scheduled or HTTP 202 means pending delivery; HTTP 207 can mix successes and failures. Inspect `platforms[]` by account ID. Use **Get a post** or available delivery events to reconcile. Where the user asks to confirm publication, check until resolved within their time and budget; retain the ID and give a pending receipt if the platform is still processing. A future schedule gets a scheduling receipt, with delivery confirmed only after a published outcome.

For a failed or partial post inspect the error and `retryHint` for each failed account. Report the successful destinations unchanged. A hint of `reconcile_first` takes precedence over `retryable=true`. If delivery is still uncertain after reconciliation, stop even when you have a post ID. Before **Retry failed platforms**, confirm all eligible targets are within the authorized scope, resolve reconnect/delay or reconciliation requirements, and apply the spending rule for retries. Never create a fresh post to repair partial delivery. On a timeout with no ID, reconcile through the existing request/idempotency history or scoped posts first. If the outcome remains ambiguous, report it instead of submitting again.

Give one row per requested account: platform, planned time and zone, last observed status, native URL/ID if returned, error and recovery step. Preserve missing destinations as unconfirmed. Separate quoted exposure from settled charges. The offline [delivery receipt helper](scripts/delivery_receipt.py) takes the approved request body followed by the most recent post response as JSON files. It matches by account and flags any omitted or unexpected destinations.

## Operation references

- [List connected accounts](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_accounts)
- [Validate a post](https://aisa.one/docs/api-reference/aisa-social/post_aisa_social_apis_v1_social_tools_validate_post)
- [Preview upcoming slots](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_queue_preview)
- [Create a post](https://aisa.one/docs/api-reference/aisa-social/post_aisa_social_apis_v1_social_posts)
- [Update a post](https://aisa.one/docs/api-reference/aisa-social/put_aisa_social_apis_v1_social_posts_postid)
- [Get a post](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_posts_postid)
- [Retry failed platforms](https://aisa.one/docs/api-reference/aisa-social/post_aisa_social_apis_v1_social_posts_postid_retry)
