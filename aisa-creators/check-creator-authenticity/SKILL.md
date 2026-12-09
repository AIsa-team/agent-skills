---
name: check-creator-authenticity
description: "Audit a creator profile for audience-authenticity signals with AIsa. Use for fake-follower checks on sampled Instagram engagers or YouTube commenters, and a separate TikTok video-view risk check; return a source-linked report with the actual population, denominator and limitations."
license: MIT
metadata:
  version: "0.1.1"
---

# Check creator authenticity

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

Start with the creator profile URL the user provides. Return an understandable,
structured authenticity report; do not ask for a spreadsheet of metrics first.
Read [the API and report contract](references/report-contract.md) before choosing
the operation or interpreting an estimate. Each platform measures something
different. A video-view estimate is not a fake-follower estimate.

## Resolve the profile and route the task

- Confirm the platform and exact creator identity from the profile URL. Remove
  tracking queries and fragments without changing the account. For share links,
  resolve the public canonical profile rather than guessing a handle or ID.
- **Instagram:** use the published `creators.check_audience_authenticity` Task for
  the canonical account profile. It classifies a sample of engaged accounts.
- **YouTube:** use the same Task for a supported channel URL. It observes a
  sample of commenters. Do not silently pass a video/Shorts link as a channel.
- **TikTok:** the audience-authenticity Task does not accept TikTok profiles.
  Mark the follower-authenticity section unsupported and run the separate
  video-view branch below when available. Do not substitute general audience
  demographics or a low engagement rate for fake-follower detection.
- For another platform, explain the current coverage and ask for a supported
  profile; do not guess a supported platform from a display name.

These are public creator checks. They do not require connecting the creator's
private social account, logging into their account, or granting publishing
permissions. Reuse the user's working AIsa connection.

## Run the audience Task and wait for its result

Discover the exact Task capability and current schema through AIsa MCP or CLI.
The current MCP operations are `task_creators.check_audience_authenticity` and
`getJob_creators.check_audience_authenticity`. The submission arguments wrap the
Task input in body and require a caller-supplied Idempotency-Key:

```json
{
  "Idempotency-Key": "<stable-key-for-this-task>",
  "body": {"input": {"profile_url": "https://www.instagram.com/<handle>/"}}
}
```

Replace the profile with the verified user-supplied URL and use a stable key for
this submission. Include X-AISA-Max-Price-USD only with the user's authorized
cap under the discovered schema. Quote the same complete MCP arguments that
will be submitted; the HTTP Task body itself is only the input envelope.

Quote the exact operation and input before execution. Use an input-specific
quote, the documented Task price cap when supported, and an idempotency key.
Keep the same key and body for reconciliation of that submission. Follow the
shared spending rules; a setup prompt does not approve arbitrary paid samples.

An accepted Job is pending, not a completed report. Retain its returned ID and
Location, respect Retry-After, and call `getJob_creators.check_audience_authenticity` with
`{"job_id":"<returned-job-id>"}` while
the status is queued, running or settling. Never submit a second paid Task merely
because the first has not finished. Stop on completed, failed or cancelled.
Read completed Job.output and preserve the returned missing-field reasons.

The new Task can be documented before it appears in a router's search results.
If the exact capability is not available, report that execution limitation and
the documentation link. Do not substitute `creators.get_audience`, invent a tool
name, bypass a rejected quote or pretend a demographic report is an authenticity
check. Any documented HTTP fallback remains subject to the shared transport and
spending gates.

## For TikTok, inspect video-view authenticity separately

Follower authenticity is unsupported for TikTok. Use the video-selection method
from the existing [TikTok fake-view workflow](https://github.com/AIsa-team/agent-skills/blob/main/aisa-creators/check-tiktok-fake-views/SKILL.md):

1. Resolve the profile handle. Discover and quote `tiktok.profiles.handle.videos`
   with the verified handle, sortBy `latest` and includePinned `true`. Build a
   bounded sample of ten distinct authored posts by original publication time,
   paging past older pinned posts and excluding reposts. Keep dates and links;
   exclude photo/carousel posts when the returned media type identifies them.
2. If a view count is missing, discover and quote
   `get_tikhub_tiktok_analytics_fetch_video_metrics` for that item before ranking.
   Select the eligible video with the highest observed views, breaking ties by
   latest publication; honor a user-selected video instead. Preserve the sample
   and eligible-video counts, unresolved views and missing pin/repost flags.
   A private/empty account or no usable video requires a public video URL, not
   a guessed ID or a claim about the profile's all-time most-viewed post.

Discover `get_tikhub_tiktok_analytics_detect_fake_views`, quote the selected
`item_id` as a string, then execute within the authorized scope. Set
`content_category` only from the documented options and available content
evidence; use `default` when uncertain. A different category changes the
benchmark, so keep it in the report. More videos require an explicit bounded
scope and a new exact quote, not an unlimited scan.

Preserve the returned fake score, estimated view share/count, provider labels,
main reason, suspicious features, observed metrics and recommendations when
present. A risk score out of 100 is distinct from the modeled fake-view
percentage; do not merge them or derive either from engagement ratios.
The current endpoint calls its risk label `confidence_level`; retain its raw
value and do not present it as statistical confidence. Carry insufficient-data
notes and conflicting estimates into the report instead of silently repairing
them. Provider-generated growth claims and modeled revenue impact are not
independently verified history or actual lost revenue.

## Return a report the user can review

Default to Markdown with these sections; provide the same structure as JSON or
a table if requested:

1. **Profile and coverage:** supplied and resolved URL, platform, returned
   identity, retrieval time and provider analysis time if supplied. State what
   was and was not examined.
2. **Audience authenticity:** one row per returned estimate, with its metric,
   population, basis, percentage and sample size. A missing sample size stays
   unknown. Do not use follower_count as its denominator or label these estimates
   as a percentage of all followers.
3. **TikTok video-view check:** applicable status, chosen video and selection
   basis, sample window, provider risk score/level, modeled view share and
   raw provider labels. Include statistical confidence only when actually
   returned. Otherwise say not applicable, unsupported,
   not checked, pending or failed, as appropriate.
4. **Evidence and limits:** links to inspected profiles/videos, coverage gaps,
   provider missing fields and conflicting results. Do not invent confidence,
   follower growth, bot classifications, comment examples or a combined score.
5. **Suggested next step:** explain what the actual evidence supports, such as
   requesting native analytics or running a small campaign pilot. Estimates are
   risk signals, not proof the creator bought followers or views.

A returned zero suspicious share is a successful estimate, not an empty result
or a reason to run the paid Task again. A not_found result, unavailable metric
or failed video check is not zero risk. Preserve successful sections when a
separate branch fails, and report the incomplete branch honestly.

## Example request

“Check [creator profile URL] and prepare an audience-authenticity report. Include
the measured population, sample size, suspicious-share estimate, evidence and
missing data. If it is TikTok, assess one breakout video from the latest ten
public posts for fake-view signals and clearly separate this from followers.”

## License

MIT — see [LICENSE](../LICENSE).
