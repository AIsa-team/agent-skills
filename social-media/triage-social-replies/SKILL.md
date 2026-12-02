---
name: triage-social-replies
description: "Investigate product feedback and unmet needs in public X replies, or prioritize inbound comments and mentions on connected social accounts. Draft responses and send only the replies selected by the user."
license: MIT
metadata:
  version: "1.1.1"
---

# Triage social replies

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

## Research public replies on X

For public product research, use AIsa’s X advanced search and public thread reads. Search names, handles, the user’s dates and job-specific terms. Confirm each result is a reply in the requested language. Resolve ambiguous brand names from the conversation. Read the parent and available follow-ups before counting an issue. Record whether the author fixed it, used a workaround, switched tools, or only asked a question.

Count distinct reporters for each issue and show replies reviewed per product. Count a cross-product reply once in the combined total. Keep original posts outside the reply denominator. Link the strongest evidence and report missing context or thin samples. For a product team, prioritize by blocked task, urgency and corroboration. For market research, name the customer group, evidence that existing features solve the problem, and a small test. A public thread supports research and drafting. Use the connected workflow below for sending.

## Assemble the connected inbox queue

Resolve the requested brand/profile and reporting window. Use **List commented posts** scoped to the intended accounts, then **Get post comments** with both post and account IDs for threads worth inspecting. The list gives counts, not the conversation text. Gather **List mentions** for supported connected accounts (seven-day window, Inbox add-on). Include coverage, stale or missing content, skipped accounts, cursor limits and partial errors. An empty or cached feed is insufficient evidence that everything was answered.

Deduplicate by platform, account and native item ID. Check parent context and existing brand replies. Rank by customer impact, urgency and whether a reply can resolve the need. Return original source link or ID, issue, priority and reason, suggested owner, reply draft, and any facts that need confirmation. Escalate items needing order or personal information to a private support channel without exposing the information publicly.

## Send a selected reply

For a comment reply, verify the parent comment on the intended post. A missing parent ID can create a top-level comment. For an Instagram mention, use `mediaId` and `commentId` for a comment mention, or `mediaId` alone for a caption mention. Keep replies to other readable mentions as drafts when a write is unsupported. Re-read a stale thread before approval to catch an existing response.

**Immediately before Reply to comment or Reply to a mention**, show the user the operation, platform, account name and `accountId`, post or thread link and native ID, applicable `commentId`/parent ID or `mediaId`, and exact final reply text. Wait for explicit approval of that destination and wording. Send only the approved reply using those identifiers. If the wording, target or operation changes, or a refreshed thread shows the item was already answered, stop and present the updated situation for a new decision.

Use an idempotency key where exposed. After an ambiguous write, inspect the thread for the original reply before considering another send. A missing reply in a cached result is inconclusive. Return the sent ID or pending outcome.

## Operation references

- [List commented posts](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_inbox_comments)
- [Get post comments](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_inbox_comments_postid)
- [List mentions](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_inbox_mentions)
- [Reply to comment](https://aisa.one/docs/api-reference/aisa-social/post_aisa_social_apis_v1_social_inbox_comments_postid)
- [Reply to a mention](https://aisa.one/docs/api-reference/aisa-social/post_aisa_social_apis_v1_social_inbox_mentions_reply)
