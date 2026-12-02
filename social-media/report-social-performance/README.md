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

## Related AIsa pages

- [Explore AIsa’s public social data](https://aisa.one/products/social)
- [Get an analytics dashboard for connected accounts](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_analytics_dashboard)
- [Read daily aggregated metrics](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_analytics_daily_metrics)
- [Connect your agent to AIsa](https://aisa.one/connect)
