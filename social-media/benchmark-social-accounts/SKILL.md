---
name: benchmark-social-accounts
description: "Benchmark named public social accounts on X, Instagram, TikTok, YouTube, LinkedIn, Facebook, Threads, and other platforms with an accessible author feed. Compare posting patterns, formats and visible engagement, with linked examples and experiments."
license: MIT
metadata:
  version: "1.0.0"
---

# Benchmark social accounts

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

## Select the peer accounts and feeds

Compare any named public accounts with accessible feeds, including accounts the user does not own. Take their handles or profile URLs, the platform for each, and a shared date window or post count. If a handle could refer to several accounts, resolve it against the named platform and confirm the intended identity from the profile. Treat accounts with the same name on different platforms as separate until the evidence links them.

Use the read routes in [Account feeds by platform](references/account-feeds.md). Start with the author's own recent posts. Only request a separate profile lookup when needed to resolve identity or to obtain a requested metric. Public feeds use the caller’s AIsa credentials and require no linked social account, even when the user includes their own public handle. On Instagram, use the public profile media feed by default. Business Discovery is an alternative when the caller already has a qualifying Instagram account linked via Facebook Login. For a platform outside the route table, discover a currently executable public author-feed operation, inspect its input schema and confirm that its results identify the requested author. If there is only a profile, keyword search, or an owned-account analytics operation, report the narrower coverage.

## Collect a comparable sample

- Apply the same window, cutoff timezone, inclusion rules and post cap across peers. Quote the scoped calls and additional pages within the task budget. Use each returned cursor unchanged and stop when it runs out or repeats. If sampling the latest N posts, report the different dates covered and avoid inferring a full posting cadence.
- Check the author ID and publication time on each item. Exclude reposts, tagged items, replies or pinned items outside the window unless the user wants those cohorts. Quotes with original commentary can form their own cohort. Stop date-based paging only when feed order supports it. Deduplicate by platform and native post ID, including overlap between tabs or pages.
- Retain account, platform, post ID/permalink, timestamp, format and available native counters. Use an explicit zero only when the source reported it. A hidden, omitted or inaccessible metric stays unknown. Report pagination, inaccessible accounts or partial sampling alongside results.

## Compare and recommend

For each account show the number sampled, actual coverage dates, format mix, and medians of comparable visible metrics by format. Show the observed denominator for each median (e.g. likes on 7 of 10 posts). Calculate posting frequency only for a fully covered time window. Keep a carousel or a thread unit consistent across peers and identify how it was counted.

Rank quantitative leaders within the same platform, format, metric definition and comparable observation period. For cross-platform comparisons, show format choices, themes, posting patterns and linked examples side by side. Keep views, impressions, likes, reactions, replies, reposts and saves separately labeled. If comparing interactions per follower within a platform, use the same visible components and a dated follower count across peers. Give the snapshot date next to the rate. Private reach or conversion requires separate authorized evidence.

Return a side-by-side comparison with representative source links (or native IDs when links are unavailable). Treat the accounts as peers unless the user names a baseline. If the user asks for experiments, tie each suggestion to an observed pattern and a measurable outcome.
