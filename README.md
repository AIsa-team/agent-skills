![AIsa switchboard showing the ten Agent Skills categories](./.github/assets/readme-headers/catalog.svg)

# AIsa Agent Skills

Production-ready skills for autonomous agents, compatible with any
[agentskills.io](https://agentskills.io) harness: Claude Code, Claude,
OpenAI Codex, Cursor, Gemini CLI, OpenCode, Goose, OpenClaw, Hermes,
and others that implement the [Agent Skills specification](https://agentskills.io/specification).

Skills are grouped by category. Each skill directory remains a
self-contained bundle with a `SKILL.md`, optional human-facing `README.md`,
and supporting scripts. One `AISA_API_KEY` covers AIsa-powered skills.
The generic AIsa Skill is the platform entry at [`platform/aisa/`](./platform/aisa/).

## Catalog

<!-- catalog:start -->

| Category | Skills | Description |
|---|---:|---|
| [Platform](./platform/) | 1 | Generic AIsa MCP and CLI entry for published tools. |
| [Financial & Markets](./financial/) | 15 | Market data, stock research, portfolios, prediction markets, and forecasting. |
| [Search & Research](./search-research/) | 12 | Web, academic, Tavily, Perplexity, and recent multi-source research. |
| [Social Media](./social-media/) | 9 | Public conversation and YouTube research, account benchmarking, social drafts and publishing, inbox triage, performance, retention, and location reviews. |
| [AI Models](./ai-models/) | 3 | Provider setup and unified routing for Chinese and global LLMs. |
| [Marketing](./marketing/) | 5 | SEO/GEO review, creator partnerships and discovery, and traffic research. |
| [E-commerce](./e-commerce/) | 4 | Product selection, market assessment, pricing, tracking, compliance research, and product content production. |
| [Creative](./creative/) | 0 | Image and video generation workflows. |
| [AIsa Connect](./AIsa-connect/) | 18 | Cross-app business, sales, marketing, scheduling, network and DevOps workflows. |
| [AIsa Creators](./aisa-creators/) | 8 | Creator discovery, campaign fit, audience analysis and TikTok commerce evidence. |

This catalog contains **75 skills**.

<!-- catalog:end -->

## Skills

<!-- skills:start -->

### [Platform](./platform/)

| Skill | Version | Description |
|---|---|---|
| [aisa](./platform/aisa/) | 1.0.1 | Discover and invoke published AIsa tools with unified MCP or the AIsa CLI (search, schema, quote, call). Use when the user wants AIsa tools or sign-in, or needs current web, company, or social data AIsa tools can fetch—even if they do not name AIsa. Do not use for OpenClaw Chinese model provider setup (aisa-provider), installing other catalog skills, or work that does not need live AIsa data. |

### [Financial & Markets](./financial/)

| Skill | Version | Description |
|---|---|---|
| [crypto-market-data](./financial/crypto-market-data/) | 1.0.1 | Query real-time and historical cryptocurrency market data via CoinGecko — simple prices, coin details, historical charts, OHLC candles, token prices by contract address, market-cap rankings, exchange data and tickers, categories, trending searches, and crypto news. Use for crypto research, price tracking, on-chain token lookup, portfolio analysis, and market-cap screening. |
| [market](./financial/market/) | 1.0.2 | Query real-time and historical financial data across equities and crypto—prices, market moves, metrics, and trends for analysis, alerts, and reporting. Use when: the user needs market data, stock analysis, watchlists, or portfolio workflows. |
| [marketpulse](./financial/marketpulse/) | 1.0.1 | Query real-time and historical financial data for equities—prices, news, financial statements, metrics, analyst estimates, insider and institutional activity, SEC filings, earnings press releases, segmented revenues, stock screening, and macro interest rates. |
| [prediction-market-arbitrage](./financial/prediction-market-arbitrage/) | 1.0.1 | Find and analyze arbitrage opportunities across prediction markets like Polymarket and Kalshi. |
| [prediction-market-arbitrage-zh](./financial/prediction-market-arbitrage-zh/) | 1.0.1 | 通过 AIsa API 发现 Polymarket 和 Kalshi 预测市场的套利机会。扫描体育市场跨平台价差、比较实时赔率、验证订单簿流动性。适用场景：预测市场套利、跨平台价差、体育博彩套利、赔率对比、无风险利润、市场低效。 Use when: the user needs market data, stock analysis, watchlists, or portfolio workflows. |
| [prediction-market-data](./financial/prediction-market-data/) | 1.0.1 | Prediction markets data - Polymarket, Kalshi markets, prices, positions, and trades |
| [prediction-market-data-zh](./financial/prediction-market-data-zh/) | 1.0.1 | 通过 AIsa API 查询跨平台预测市场数据。支持 Polymarket 和 Kalshi 的市场行情、价格、订单簿、K线、持仓和交易记录。适用场景：查询预测市场赔率、选举博彩、事件概率、市场情绪、Polymarket 价格、Kalshi 价格、体育博彩赔率、钱包盈亏、跨平台市场对比。 Use when: the user needs market data, stock analysis, watchlists, or portfolio workflows. |
| [stock-analysis](./financial/stock-analysis/) | 1.0.1 | Analyze stocks and cryptocurrencies with 8-dimension scoring via AIsa API. Provides BUY/HOLD/SELL signals with confidence levels, entry/target/stop prices, and risk flags. Supports single or multi-ticker analysis with optional fast mode and JSON output. Use when the user asks to analyze a stock, check a ticker, or compare investments. |
| [stock-dividend](./financial/stock-dividend/) | 1.0.3 | Analyze read-only dividend metrics for stocks via AIsa API. Provides yield, payout ratio, growth CAGR, safety score, income rating, and Dividend Aristocrat/King status without placing trades, making purchases, or managing brokerage accounts. Use when: the user needs market data, stock analysis, dividend research, or read-only financial data workflows. |
| [stock-hot](./financial/stock-hot/) | 1.0.1 | Hot Scanner — find the most trending and high-momentum stocks and crypto right now via AIsa API. Top gainers, losers, most active by volume, crypto highlights, news catalysts, and top 5 watchlist picks. Use when the user asks about trending stocks, what's hot, market movers, or momentum plays. |
| [stock-portfolio](./financial/stock-portfolio/) | 1.0.1 | Manage investment portfolios with live P&L tracking via AIsa API. Create, add, update, remove positions, rename, and show portfolio summary with real-time profit/loss. Use when the user wants to track investments, manage a portfolio, check P&L, or add/remove holdings. |
| [stock-rumors](./financial/stock-rumors/) | 1.0.1 | Rumor Scanner — find early signals including M&A rumors, insider activity, analyst upgrades/downgrades, social whispers, and SEC/regulatory activity via AIsa API. Ranked by impact score. Use when the user asks about rumors, insider trading, M&A activity, analyst changes, or early market signals. |
| [stock-watchlist](./financial/stock-watchlist/) | 1.0.1 | DEPRECATED (documented helper script is not published; see SKILL.md banner). Manage a stock/crypto watchlist with price target and stop-loss alerts via AIsa API. Add, remove, list, and check tickers with live price alerts. Use when the user wants to track stocks, set price alerts, manage a watchlist, or check triggered alerts. |
| [trend-forecast](./financial/trend-forecast/) | 1.0.1 | Multi-signal trend forecasting for autonomous agents. Combines prediction market odds, Twitter/X social sentiment, news velocity, and stock market data into a unified trend analysis with confidence scoring. Powered by AIsa — one API key, five data streams.  |
| [us-stock-analyst](./financial/us-stock-analyst/) | 1.0.2 | Professional US stock analysis with financial data, news, social sentiment, and multi-model AI. Comprehensive reports at $0.02-0.10 per analysis. Use when: the user needs market data, stock analysis, watchlists, or portfolio workflows. |

### [Search & Research](./search-research/)

| Skill | Version | Description |
|---|---|---|
| [aisa-tavily](./search-research/aisa-tavily/) | 1.0.1 | Search the web and extract public page content through AIsa's Tavily-backed API relay. Use when: the user needs web search, source discovery, current news lookup, or URL content extraction. Supports concise result sets, deeper research, and news-focused queries. |
| [last30days](./search-research/last30days/) | 1.1.1 | Research the last 30 days across Reddit, X, YouTube, TikTok, Instagram, Hacker News, Polymarket, GitHub, and grounded web search. Returns a ranked, clustered brief with citations. Use when the task needs recent social evidence, competitor comparisons, launch reactions, trend scans, or person/company profiles. |
| [last30days-zh](./search-research/last30days-zh/) | 1.0.10 | 聚合最近 30 天的 Reddit、X/Twitter、YouTube、TikTok、Instagram、Hacker News、Polymarket 和 web search 结果. Use when: the user needs recent multi-source research across the last 30 days. |
| [multi-search](./search-research/multi-search/) | 1.0.1 | Parallel multi-source search combining Web, Scholar, Smart, and Tavily results with confidence scoring and AI synthesis. Best for comprehensive research requiring cross-source validation. Use when: the user needs web search, research, source discovery, or content extraction. |
| [multi-source-search](./search-research/multi-source-search/) | 1.0.1 | Multi-source intelligent search for agents. Retrieval across web, scholar, Tavily, and Perplexity Sonar models. |
| [perplexity-research](./search-research/perplexity-research/) | 1.0.1 | Deep research using Perplexity Sonar models via AIsa API. Provides synthesized answers with citations. Supports 4 models from fast to exhaustive deep research. Use when: the user needs web search, research, source discovery, or content extraction. |
| [perplexity-search](./search-research/perplexity-search/) | 1.0.1 | Perplexity Sonar search and answer generation through AIsa. Use when the task is specifically to call Perplexity Sonar, Sonar Pro, Sonar Reasoning Pro, or Sonar Deep Research for citation-backed web answers, analytical reasoning, or long-form research reports. |
| [scholar-search](./search-research/scholar-search/) | 1.0.1 | Search academic papers and scholarly articles via AIsa Scholar endpoint. Supports year range filtering for targeted research. Use when: the user needs web search, research, source discovery, or content extraction. |
| [smart-search](./search-research/smart-search/) | 1.0.1 | Intelligent hybrid search combining web and academic sources via AIsa Smart Search endpoint. Best when you need both web and scholarly results. Use when: the user needs web search, research, source discovery, or content extraction. |
| [tavily-extract](./search-research/tavily-extract/) | 1.0.1 | Extract clean, readable content from one or more URLs using Tavily Extract via AIsa API. Useful for reading full articles without visiting the page. Use when: the user needs web search, research, source discovery, or content extraction. |
| [tavily-search](./search-research/tavily-search/) | 1.0.1 | Advanced web search via Tavily through AIsa API. Supports search depth, topic filtering (general/news/finance), time ranges, domain inclusion/exclusion, and LLM-generated answers. Use when: the user needs web search, research, source discovery, or content extraction. |
| [web-search](./search-research/web-search/) | 1.0.1 | Search the web using AIsa Scholar Web endpoint. Returns structured web results with titles, URLs, and snippets. Use when: the user needs web search, research, source discovery, or content extraction. |

### [Social Media](./social-media/)

| Skill | Version | Description |
|---|---|---|
| [benchmark-social-accounts](./social-media/benchmark-social-accounts/) | 1.0.0 | Benchmark named public social accounts on X, Instagram, TikTok, YouTube, LinkedIn, Facebook, Threads, and other platforms with an accessible author feed. Compare posting patterns, formats and visible engagement, with linked examples and experiments. |
| [find-social-conversations](./social-media/find-social-conversations/) | 1.0.0 | Find public X conversations about a product, problem, buying decision or topic. Return a dated, source-linked shortlist with the need expressed in each thread and a useful contribution the user could make. |
| [improve-youtube-retention](./social-media/improve-youtube-retention/) | 1.1.0 | Plan a YouTube video from the structure of widely watched videos in the same category, or use your own channel’s retention curve and timed captions to choose timestamped edits to test. |
| [manage-location-reviews](./social-media/manage-location-reviews/) | 1.1.0 | Analyze public Google Maps reviews by location or triage unanswered reviews on connected Google Business Profiles and Facebook Pages. Draft responses and send selected replies with authorization. |
| [prepare-social-posts](./social-media/prepare-social-posts/) | 1.0.0 | Turn a supplied campaign brief and brand assets into platform-specific post drafts. Produce editable copy, media assignments, and a validation result for each intended destination before scheduling or publishing. |
| [publish-social-posts](./social-media/publish-social-posts/) | 1.0.1 | Publish or schedule approved social content to specified connected accounts. Validate each target, track delivery, and return per-account receipts or actionable failures for immediate and scheduled posts. |
| [report-social-performance](./social-media/report-social-performance/) | 1.1.0 | Report performance changes across comparable periods using connected social analytics or public Instagram posts. Compare engagement, identify standout posts, and suggest measurable content tests. |
| [triage-social-replies](./social-media/triage-social-replies/) | 1.1.1 | Investigate product feedback and unmet needs in public X replies, or prioritize inbound comments and mentions on connected social accounts. Draft responses and send only the replies selected by the user. |
| [youtube-search](./social-media/youtube-search/) | 2.0.0 | Research a YouTube topic using public search results. Build a ranked board of videos, channels or playlists, compare recurring title angles, and identify questions underserved in the retrieved sample. |

### [AI Models](./ai-models/)

| Skill | Version | Description |
|---|---|---|
| [aisa-provider](./ai-models/aisa-provider/) | 1.0.1 | Configure AIsa as a first-class model provider for OpenClaw, enabling production access to major Chinese AI models (Qwen, DeepSeek, Kimi K2.5, Doubao) through official partnerships with Alibaba Cloud, BytePlus, and Moonshot. Use this skill when the user wants to set up Chinese AI models, configure AIsa API access, compare pricing between AIsa and other providers (OpenRouter, Bailian), switch between Qwen/DeepSeek/Kimi models, or troubleshoot AIsa provider configuration in OpenClaw. Also use when the user mentions AISA_API_KEY, asks about Chinese LLM pricing, Kimi K2.5 setup, or needs help with Qwen Key Account setup. |
| [cn-llm](./ai-models/cn-llm/) | 1.0.1 | China LLM Gateway - Unified interface for Chinese LLMs including Qwen, DeepSeek, GLM, Baichuan. OpenAI compatible, one API Key for all models. Use when: the user needs model routing, provider setup, or Chinese LLM access guidance. |
| [llm-router](./ai-models/llm-router/) | 1.0.1 | Unified LLM Gateway - One API for 70+ AI models. Route to GPT, Claude, Gemini, Qwen, Deepseek, Grok and more with a single API key. Use when: the user needs model routing, provider setup, or Chinese LLM access guidance. |

### [Marketing](./marketing/)

| Skill | Version | Description |
|---|---|---|
| [article-seo-geo-review](./marketing/article-seo-geo-review/) | 1.0.1 | Use this skill when a user wants an article, blog post, landing page draft, or published URL reviewed for SEO and GEO (generative engine optimization, AI search visibility, being cited by AI Overviews, Google AI Mode, ChatGPT, or Perplexity). It runs one pipeline through AIsa APIs — keyword metrics (DataForSEO + SEMrush), live Google SERP and AI Mode, top-ranking competitor pages, content-gap detection, deterministic on-page SEO and GEO checks, AI answer-engine citation checks, LLM rewrite suggestions — and returns a scored Markdown report plus JSON evidence. Trigger phrases include "review this article for SEO", "GEO audit", "will AI cite this", "content gap vs competitors", "SEO scorecard", "/review-article". |
| [creator-marketing](./marketing/creator-marketing/) | 0.0.2 | Plan creator, influencer and ambassador partnerships for a brand or agency client. Find and assess candidates, structure compensation and usage rights, draft outreach and creative briefs, and measure qualified outcomes. Use for creator sourcing, gifting, sponsorships and UGC programs; connected-account diagnosis and campaign execution use their specialist workflows. |
| [kol-creator-discovery](./marketing/kol-creator-discovery/) | 1.0.1 | Use this skill when a user needs KOL or influencer research, creator email lookup, similar-creator discovery, outreach-list building, influencer prospecting, or a contact table from TikTok, Instagram, or YouTube profile URLs. It uses AIsa's WaveInflu APIs to find verified creator emails, match similar YouTube or TikTok creators, enrich each recommended profile with contact emails, and return an outreach-ready Markdown table without inventing missing data. |
| [seo-keyword-research](./marketing/seo-keyword-research/) | 1.0.1 | Use this skill when a user asks for SEO keyword research, keyword discovery, search volume analysis, keyword difficulty, search intent mapping, topic clusters, content opportunities, competitor keyword gaps, or a keyword strategy for a domain, URL, product, market, or seed topic. When a website is provided, crawl and interpret the site first, then use AIsa API access to DataForSEO keyword, SERP, trend, Labs, and OnPage endpoints plus AIsa LLM reasoning to find non-brand keyword opportunities. |
| [use-similarweb](./marketing/use-similarweb/) | 1.1.1 | Retrieve Similarweb website and competitor intelligence through AIsa: traffic, engagement, audience, sources, rankings, technologies, and search performance. Use for Similarweb data requests, with live contract discovery, request quotes, authorized budgets, and actual-charge reporting. |

### [E-commerce](./e-commerce/)

| Skill | Version | Description |
|---|---|---|
| [compliance-checker](./e-commerce/compliance-checker/) | 1.0.0 | Check cross-border selling requirements for a product, destination, planned selling period and marketplace. Use when a seller asks what they need before selling overseas, which documents or labels are missing, or whether listing claims match their evidence. Start with 'I want to sell X to Y' and progressively clarify critical details; research official regulations and platform policies through AIsa. |
| [e-commerce-content-studio](./e-commerce/e-commerce-content-studio/) | 1.1.0 | Create platform-specific product images, localized listing copy and product videos with AIsa. Use for 商品图、商品文案 and listing content for Amazon US, TikTok Shop US or Shopify product pages. Requires real product photos, current platform research and a user-approved creative playbook; offers suitable models from the live AIsa catalog. |
| [product-selection](./e-commerce/product-selection/) | 1.0.2 | Select products to sell, compare suitable destination markets, and calculate viable prices for sellers. Use for product selection, product-market fit, marketplace assortment research, competitor price comparisons and landed-cost pricing. Supports sellers with no starting preference, a chosen market, or a chosen product; uses AIsa MCP for live evidence and TypeScript helpers for ranking and pricing. |
| [product-tracking](./e-commerce/product-tracking/) | 1.0.1 | Track a specified product, competitor SKU or ASIN over time: product prices, availability, ratings and public demand signals. Use for product watchlists, competitor price monitoring and changes since a previous observation. Amazon US is supported through AIsa DataForSEO with persistent local snapshots. Seller-level information is not supported. |

### [Creative](./creative/)

| Skill | Version | Description |
|---|---|---|

### [AIsa Connect](./AIsa-connect/)

| Skill | Version | Description |
|---|---|---|
| [appointment-scheduling](./AIsa-connect/appointment-scheduling/) | 0.1.2 | Coordinate appointment scheduling across calendar, booking, video meeting and communication apps with AIsa Connect. Use to find meeting windows, prepare booking links, draft invitations or make specifically authorized bookings; not automatic scheduling from untrusted email instructions. |
| [content-calendar](./AIsa-connect/content-calendar/) | 0.1.2 | Plan and maintain a multi-channel content calendar from real product information, brand assets and past content through AIsa Connect. Use for weekly editorial plans, repurposing, channel briefs and draft copy; not lifecycle email enrollment or automatic publishing. |
| [crm-automation](./AIsa-connect/crm-automation/) | 0.1.2 | Audit CRM data quality and prepare evidence-backed fixes with AIsa Connect. Use for duplicate contacts, missing owners or fields, stale close dates and record reconciliation in HubSpot, Salesforce or Pipedrive; not another meeting summary or automatic deal-stage advancement. |
| [devops-automation](./AIsa-connect/devops-automation/) | 0.1.2 | Correlate repository changes, CI jobs, monitoring and existing issues through AIsa Connect. Use to triage failing builds, explain a regression window and prepare an engineering handoff; not an autonomous deploy, rerun, rollback or code-changing agent. |
| [ecommerce-operations](./AIsa-connect/ecommerce-operations/) | 0.1.0 | Coordinate store orders, shipping exceptions, returns and customer follow-ups through AIsa Connect. Use for daily ecommerce operations across the user’s store, fulfillment and support apps; not an automatic refund or pricing agent. |
| [email-marketing-automation](./AIsa-connect/email-marketing-automation/) | 0.1.2 | Design audience segments, lifecycle email sequences, entry/exit rules and reviewable platform drafts through AIsa Connect. Use for welcome, nurture or re-engagement automation across Mailchimp, Klaviyo, CRM and commerce data; not cold outreach or unapproved campaign activation. |
| [marketing-analytics](./AIsa-connect/marketing-analytics/) | 0.1.2 | Analyze acquisition, funnel conversion, sales outcomes and customer feedback across connected marketing apps with AIsa. Use for weekly marketing performance reviews, channel comparisons and evidence-based growth experiments; not campaign activation or budget changes. |
| [meeting-notes](./AIsa-connect/meeting-notes/) | 0.1.2 | Turn a customer call transcript into meeting notes, decisions, action owners, a follow-up email and proposed CRM updates through AIsa Connect. Use after discovery, demo or onboarding calls; not for recording meetings or a general CRM hygiene audit. |
| [network-automation](./AIsa-connect/network-automation/) | 0.1.2 | Build a routine network health review from existing telemetry, device inventory and tickets through AIsa Connect. Use for branch health checks, asset reconciliation and evidence-linked Jira or Slack updates; not autonomous network configuration or incident command. |
| [outbound-sales](./AIsa-connect/outbound-sales/) | 0.1.0 | Research target accounts, reconcile CRM history and prepare personalized prospect outreach through AIsa Connect and AIsa research tools. Use for bounded outbound prospecting and approved follow-ups, not marketing campaign enrollment or indiscriminate bulk email. |
| [pipeline-management](./AIsa-connect/pipeline-management/) | 0.1.0 | Analyze deal stages, recent activity, stalled opportunities and next steps through AIsa Connect. Use for source-linked sales pipeline reviews and specifically requested deal follow-ups; keep contact deduplication and field cleanup in CRM Automation. |
| [project-management](./AIsa-connect/project-management/) | 0.1.0 | Review project tasks, milestones, dependencies and delivery risks through AIsa Connect. Use to find blockers, plan a recovery sequence and carry out scoped task updates in the user’s tracker; not a general business weekly report. |
| [recruiting](./AIsa-connect/recruiting/) | 0.1.0 | Coordinate recruiting records, interview logistics and candidate follow-ups through AIsa Connect. Use for ATS status summaries, scheduling gaps and human-reviewed hiring handoffs; not automated candidate ranking, rejection or hiring decisions. |
| [seo-automation](./AIsa-connect/seo-automation/) | 0.1.0 | Investigate search performance and prepare a prioritized SEO backlog through AIsa Connect and AIsa SEO tools. Use for Search Console query/page reviews, content opportunities and reviewed metadata or content updates; not guaranteed rankings or automated indexing requests. |
| [social-media-marketing](./AIsa-connect/social-media-marketing/) | 0.1.0 | Research social content ideas, connect the user’s own social accounts and prepare or publish approved platform-specific posts with AIsa Social and AIsa Connect. Use for evidence-backed topic research, account authorization and scoped posting, not an autonomous ad campaign. |
| [supply-chain-management](./AIsa-connect/supply-chain-management/) | 0.1.0 | Review inventory, supplier deliveries and purchasing needs through AIsa Connect. Use for shortage checks, replenishment plans, overdue purchase orders and supplier follow-ups across the user’s selected store, ERP and team tools. |
| [team-communication](./AIsa-connect/team-communication/) | 0.1.0 | Bring selected team conversations, email and project updates into a decision digest and follow-up queue through AIsa Connect. Use for unanswered requests, cross-channel handoffs and team updates; not recording a meeting or reading every workspace. |
| [weekly-report](./AIsa-connect/weekly-report/) | 0.1.2 | Create a weekly business report from CRM, payment, calendar, email and team updates through AIsa Connect. Use for weekly briefings, pipeline and cash follow-ups, owner decisions and next-week priorities; keep marketing channel analysis in Marketing Analytics. |

### [AIsa Creators](./aisa-creators/)

| Skill | Version | Description |
|---|---|---|
| [analyze-creator-audience](./aisa-creators/analyze-creator-audience/) | 0.1.1 | Use AIsa audience reports to assess whether a known creator reaches a campaign market and audience, with source-specific coverage. |
| [check-creator-authenticity](./aisa-creators/check-creator-authenticity/) | 0.1.1 | Audit a creator profile for audience-authenticity signals with AIsa. Use for fake-follower checks on sampled Instagram engagers or YouTube commenters, and a separate TikTok video-view risk check; return a source-linked report with the actual population, denominator and limitations. |
| [check-creator-shop-sales](./aisa-creators/check-creator-shop-sales/) | 0.1.1 | Use AIsa creator commerce and TikTok Shop data to review a creator’s sales history, product mix and suitability for an affiliate campaign. |
| [check-tiktok-fake-views](./aisa-creators/check-tiktok-fake-views/) | 0.1.1 | Assess view inflation for a TikTok video or the most-viewed of a creator’s ten latest posts, with a sourced risk score and collaboration recommendation. |
| [find-competitor-creators](./aisa-creators/find-competitor-creators/) | 0.1.1 | Use AIsa social and commerce data to study competitor creator campaigns, identify disclosed partners and prioritize outreach. |
| [find-creators-by-brief](./aisa-creators/find-creators-by-brief/) | 0.1.1 | Use AIsa to turn a product, market and campaign goal into a creator shortlist with public contacts, content fit and an invitation draft. |
| [find-creators-by-keyword](./aisa-creators/find-creators-by-keyword/) | 0.1.1 | Use AIsa social post search to identify creators who repeatedly publish about buyer keywords, hashtags or local phrases. |
| [find-similar-creators](./aisa-creators/find-similar-creators/) | 0.1.1 | Use AIsa to expand a known creator profile into comparable accounts, exclude the seed and prepare a contactable campaign shortlist. |

<!-- skills:end -->

## Review Note

Subset skills are intentionally retained as separate discovery and entry points.
The merge analysis is in [SKILL_DEDUP_ANALYSIS.md](./SKILL_DEDUP_ANALYSIS.md).

## Releases and maintenance

All skills are distributed from this repository and its per-skill GitHub releases. Categories organize the source catalog; no separate category repositories are required. Each skill declares an independent version and maintenance manifest. See [SKILL_MAINTENANCE.md](./SKILL_MAINTENANCE.md) for releasing, reviewing upstream changes, runtime checks, and 14-day freshness warnings.

Every AIsa API path a skill mentions is validated against the published OpenAPI contract (`https://aisa.one/openapi.json`) by [`scripts/validate_skills.py`](./scripts/validate_skills.py), which CI runs on every pull request and push to `main`.
