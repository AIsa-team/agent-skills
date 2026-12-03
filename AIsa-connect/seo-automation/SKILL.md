---
name: seo-automation
description: "Investigate search performance and prepare a prioritized SEO backlog through AIsa Connect and AIsa SEO tools. Use for Search Console query/page reviews, content opportunities and reviewed metadata or content updates; not guaranteed rankings or automated indexing requests."
license: MIT
metadata:
  version: "0.1.0"
---

# SEO Automation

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

Marketing teams, SEO practitioners and business owners. Work with the app accounts the user selects for this task.

Before any task data operation, read
[references/connect-runtime.md](references/connect-runtime.md). First ask the app
question below for unresolved roles and wait for the user's choices. Then discover
those apps, reuse verified active connections and show real authorization links
for missing required connections. Ask the user to click and authorize their own
account; verify connection success, account identity and permissions before
continuing the original task. Installing this Skill alone does not connect apps.

## Ask which apps the user uses

Ask in the user's language, reusing any choices already supplied:

> Which site and Search Console property should I review? Which analytics, SEO and content apps do you use, and where should the backlog go? If you prefer AIsa’s built-in SEO data, you do not need to connect a separate Semrush account.

Connect only the selected apps needed for the agreed scope. Apps below are
alternatives, not a mandatory bundle. If a required app is unsupported or remains
unconnected, ask whether to change scope; do not silently use another account or
sample data. After authorization, proceed to the workflow below and produce the
real result instead of stopping at setup.

## App roles

| App or category | Purpose |
|---|---|
| Google Search Console | The selected property’s real queries, pages, clicks, impressions and inspection results |
| Semrush or available AIsa SEO data | Compatible keyword, organic competitor and domain evidence; available metrics depend on the discovered tool |
| Google Analytics, if needed | Traffic and conversion context, with its own attribution and timezone |
| WordPress, Google Docs, Notion or Google Sheets; Slack if requested | Existing content, reviewable briefs, a prioritized backlog and approved changes |

## Set the site and comparison scope

Resolve the domain/property, page or topic scope, country/language, device,
reporting dates and comparison window. Verify property access and exact site
identifier; a domain property and a URL-prefix property are different. Reuse
the user’s analytics and CMS choices; connect only the sources needed for the
requested mode. State unavailable metrics instead of inventing them.

## Move from search evidence to specific work

1. Read search queries/pages and comparable period data with consistent filters.
   Respect result and pagination limits; a top-row extract is not the whole site.
   Separate data freshness and reporting timezone across sources. Do not equate
   GA sessions, Search Console clicks and estimated competitor traffic.
2. Locate pages or queries with material changes. Distinguish impressions,
   position and click-through changes. A click decline alone is not evidence of
   a penalty, algorithm update or technical defect. Check segmented evidence
   and formulate testable explanations, including what remains unknown.
3. Inspect actual affected pages where authorized. Check HTTP status/redirects,
   canonical and hreflang, robots.txt crawl permissions, meta/X-Robots-Tag indexing
   directives, document title, H1 hierarchy and useful image alternatives.
   “Not indexed” does not itself establish a current noindex or robots block.
   An old inspection snapshot is not a live fetch. Distinguish descriptive images
   from decorative images whose empty alt is appropriate.
4. Add keyword/content opportunities from supported data. Preserve provider,
   geography, date and units for volume or difficulty. The Semrush connector's
   available actions may provide organic terms without keyword volume/difficulty;
   discover another supported source only within the agreed scope, or mark those
   metrics unavailable. Avoid artificial keyword-density targets and ranking
   guarantees. Recommend one clear search intent and page purpose per brief.
5. Prioritize concrete tasks with affected URLs, evidence, suggested title or
   heading/content change, expected rationale, owner and uncertainty. Reuse the
   current backlog and deduplicate by canonical URL and issue type. Show the
   exact new text or structured change before an unapproved CMS write.
6. Execute specifically approved content or metadata actions through the selected
   supported CMS. Re-read the target to preserve concurrent edits, verify the
   saved revision, and distinguish a saved draft from a published page. A sitemap
   submission or URL inspection is not an indexing request; do not claim this
   workflow can force indexing, and do not substitute an undocumented endpoint.

## App notes

Re-discover the current action schemas before use.

- Resolve GSC through the selected app's actions, not a similarly named GA4,
  Ads or public-search tool. Keep siteUrl/property IDs and reporting dates in
  the fields the discovered Search Console action specifies.
- Generic runner fields being optional does not establish the quote service's
  requirements. Always preserve the connection's verified end-user identity.
- An inspection snapshot and a live URL test are different. Only use a live-test
  or request-indexing capability when it is actually exposed and authorized.

## Deliverable

A source-linked SEO review and prioritized URL/query backlog with filter/date coverage, diagnostic evidence, content briefs or exact proposed metadata, and verified saved changes. Label estimated versus first-party metrics.

## Try it

“Review the last 28 days of search performance and find pages worth improving. Ask which Search Console, analytics and content apps I use, then prepare SEO priorities and draft changes before publishing anything.”

## License

MIT — see [LICENSE](../LICENSE).
