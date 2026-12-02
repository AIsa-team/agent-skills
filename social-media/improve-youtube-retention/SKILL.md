---
name: improve-youtube-retention
description: "Plan a YouTube video from the structure of widely watched videos in the same category, or use your own channel’s retention curve and timed captions to choose timestamped edits to test."
license: MIT
metadata:
  version: "1.1.0"
---

# Improve YouTube retention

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

## Plan a video from public examples

When the user is planning a video, use the topic, audience, format and target runtime in their brief. Public research can begin without an owned account. Search YouTube in the relevant language and market. Define what qualifies as a peer and what “high performing” means for this request. For example, compare cumulative public views among same-format, similar-length results on a specified page, with one upload per creator. Keep the query, snapshot date, eligible count, ranking metric and actual runtime visible. Cumulative views favor older uploads. A request about recent traction calls for a comparable publication window or dated view changes.

Inspect timestamped public chapters, accessible timed captions, or supplied footage for the selected videos. Link the timestamps behind observations such as when a demonstration starts, how the creator orders steps, or when the first example gives way to advanced material. Chapter labels support claims about topic and sequence. Claims about delivery, visuals or a specific spoken hook need corresponding footage or captions. If a video lacks usable timing evidence, report the gap and identify any replacement in the ranking.

Translate the evidence into an original filming outline for the user’s own audience and runtime. Give each segment a time range, a viewer question or payoff, and a concrete action to film. Identify which choices recur in the sample and which are your proposed edits. Public views and chapters do not measure retention. Offer a test the creator can run after publishing, such as comparing 30-second retention against comparable videos on their own channel.

## Get the evidence for an owned video

Resolve the owned YouTube account and video ID. Use **Get YouTube video retention curve** for that pair and requested period. This requires the YouTube analytics read scope. Preserve `durationSeconds`, the returned range, `scopeStatus`, `provisionalSince` and any note. A sparse or empty curve can reflect low volume or processing delay. Report that limitation before inferring a drop.

If available, get **Get a YouTube video transcript** for the same account/video and requested language with `format=json`. Retain track language and kind. A missing track permits curve-only analysis. A public video URL does not grant access to owned analytics or captions.

## Match the curve to the edit

Use [align retention and captions](scripts/align_retention.py) with a saved retention JSON file and optionally a caption JSON file. The helper maps adjacent observed changes to video time and returns their intersecting cues, including overlapping auto-captions. The elapsed ratio marks the end of each interval; use duration to derive seconds. If duration is unavailable, use fractional positions. Absolute watch ratio can exceed 1 on rewinds. Relative retention is a different comparison with videos of similar length.

Deliver a timestamped edit list with the observed drop or rise, a caption excerpt where available, a plausible explanation labelled as a hypothesis, and a specific cut, reorder or demonstration to test. Verify any visual explanation from supplied footage. Mark provisional periods; never claim per-day curves or infer why an individual viewer left. Include an outcome to compare after a new edit, such as the retention change across the same introduction.

## Operation references

- [Search public YouTube videos](https://aisa.one/docs/api-reference/search/get_youtube-search)
- [Get YouTube video retention curve](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_analytics_youtube__5a9837)
- [Get a YouTube video transcript](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_accounts_accountid_74e10b)
