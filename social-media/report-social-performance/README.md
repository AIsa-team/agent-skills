# Report social performance

Compare how a social account performed across two periods, find the posts behind the change, and decide what to test next. Use public Instagram profiles for a follower-based engagement report, or connect an owned account to report on reach and other private metrics.

## Add the skill to your agent

Run this from your project with Node.js 22.20 or later. To target Codex, append `--agent codex`. For Claude Code, append `--agent claude-code`.

```sh
npx skills add https://github.com/AIsa-team/agent-skills/tree/main/social-media/report-social-performance
```

From a local checkout, run `npx skills add ./social-media/report-social-performance` at the repository root. [Connect your agent to AIsa](https://aisa.one/connect)

## Instagram Insights for public accounts

**Which Formula 1 driver had the higher Instagram engagement rate, Kimi Antonelli or Oscar Piastri?** From November 1–28, 2026, Antonelli’s median post earned **6.10 visible interactions per 100 followers**, compared with **4.78** for Piastri. You can calculate this from public likes, comments and follower counts. Instagram reserves reach, saves and unique accounts engaged for owner-authorized Insights. [Instagram’s guide to Insights](https://business.facebook.com/business/news/instagram/introducing-instagram-reels-and-live-insights-tools)

```text
Use report-social-performance to compare @kimi.antonelli and @oscarpiastri on Instagram.
Use only public AIsa profile and feed reads. Compare posts published November 1–28, 2026
with October 4–31, 2026, inclusive in UTC. Record each account’s follower count and the
snapshot date. Read up to six feed pages per account, stopping when the chronological
feed covers both periods. Check pinned posts by date and report any incomplete coverage.

Keep posts whose primary author is the driver. Count each carousel once, deduplicate
by shortcode, and skip hidden or missing counts. For each post calculate
100 × (visible likes + comments) / the account’s follower snapshot. Show each period’s
median and usable post count, plus the change in percentage points. Link each driver’s
highest-rate November post and suggest one measurable content test for each account.

Render one charcoal AIsa card with orange accents. Label the follower snapshot date
and actual AIsa cost in USD, or “unavailable”. Use public counters for this report.
```

![Instagram engagement rates for two F1 drivers. Kimi Antonelli rose from 5.97% across eight posts to 6.10% across 15. Oscar Piastri held at 4.78% across three and six posts.](assets/instagram-insights-f1-engagement-rates-2026-12-01.png)

| Public account | Followers on Dec 1, 2026 | Oct 4–31 · median (posts) | Nov 1–28 · median (posts) | Change |
| --- | ---: | ---: | ---: | --- |
| [Kimi Antonelli](https://www.instagram.com/kimi.antonelli/) | 11,072,199 | 5.97% (8) | **6.10% (15)** | Up 0.12 percentage points |
| [Oscar Piastri](https://www.instagram.com/oscarpiastri/) | 6,782,705 | 4.78% (3) | **4.78% (6)** | Down less than 0.01 percentage points |

**Antonelli’s standout was a single photo celebrating a championship.** By the December 1 snapshot, the November 2 post had 4,182,043 likes and 42,130 comments, a 38.15% rate. Even with that post, his November median rose only slightly. Test a first-person caption against a results-only caption on comparable race weekends and compare seven-day engagement rates. [View Antonelli’s post](https://www.instagram.com/p/DfOXponquFh/)

**Piastri’s standout was a single photo from Las Vegas.** His November 22 post drew 624,807 likes and 5,414 comments, a 9.29% rate. On future race weekends, test a single photo against a carousel with a similar caption and compare their rates at seven days. [View Piastri’s post](https://www.instagram.com/p/DgDZX2auYFp/)

The two-account report cost **$0.01504** in AIsa charges for two profile reads and six feed pages. The periods group posts by publication date. Counts reflect the December 1 snapshot, so older posts had longer to accumulate interactions. Changes use unrounded medians.

<details>
<summary>How we chose the accounts and search term</summary>

We screened eight verified public F1 driver accounts on the same dates. Six had at least three usable posts in each period. Antonelli and Piastri ranked first and second by November median among those six. This ranking describes the shortlist. The additional screening reads cost $0.04324. [Formula 1 driver grid](https://www.formula1.com/en/results/2026/races/1294/spain/starting-grid)

“Instagram Insights” led 175 relevant phrases at an estimated 12,100 U.S. English Google searches per month for November 2025–October 2026. AIsa keyword discovery and volume checks cost $0.114, separate from the public Instagram reads. [Google historical search metrics](https://developers.google.com/google-ads/api/docs/keyword-planning/generate-historical-metrics)

</details>

## Related AIsa pages

- [Explore AIsa’s public social data](https://aisa.one/products/social)
- [Get an analytics dashboard for connected accounts](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_analytics_dashboard)
- [Read daily aggregated metrics](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_analytics_daily_metrics)
- [Connect your agent to AIsa](https://aisa.one/connect)
