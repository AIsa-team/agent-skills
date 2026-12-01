# Report social performance

Explain what changed on a social channel, show the comparison behind the headline, and propose a test the team can measure next period.

## Add the skill to your agent

```sh
npx skills add https://github.com/AIsa-team/agent-skills/tree/main/social-media/report-social-performance
```

From a checkout that contains this skill, run `npx skills add ./social-media/report-social-performance` at the repository root. [Connect your agent to AIsa](https://aisa.one/docs/agent-quickstart)

These examples use channel owners’ published reporting. For your own AIsa-connected profile, ask for inclusive UTC dates, a previous-period comparison, and the dashboard’s last sync. Activity earned during a period and lifetime totals on posts published during that period answer different questions.

## Report TikTok’s share of a campaign

Show how much one channel contributed and give the team a creative example to inspect.

```text
Use report-social-performance with Channel 4’s public Paris 2024 Paralympics wrap-up
(https://www.channel4.com/press/news/twenty-million-watch-channel-4-paralympics-tv-coverage-channel-secures-biggest-audience).
Calculate TikTok’s share of reported social views and link one named clip. Label the
reporting scope and propose two measurable tests.
```

![TikTok share of public campaign views with a named sports clip.](assets/paralympics-tiktok-share-2026-12-01.png)

Test a replay-first opening against a context-first opening using completion rate. Test a single-throw clip against a two-throw sequence using median views at seven days. The AIsa source read cost $0.00. [Campaign report](https://www.channel4.com/press/news/twenty-million-watch-channel-4-paralympics-tv-coverage-channel-secures-biggest-audience) · [Dan Pembroke clip](https://www.tiktok.com/@channel4sport/video/7411433792553897249)

## Compare YouTube views year over year

Use like-for-like quarters and keep a standout upload separate from the channel total.

```text
Use report-social-performance with Channel 4’s Q1 2024 social update
(https://www.channel4.com/press/news/channel-4-trebles-viewing-tv-shows-youtube-and-digital-first-hits-channel-40).
Compare UK YouTube full-episode views with Q1 2023. Show the absolute change, the
publisher’s rounded percentage, one standout and two follow-up tests.
```

![Two comparable UK YouTube quarters and one standout documentary.](assets/channel-four-youtube-growth-2026-12-01.png)

Test a documentary playlist against a single-episode link using views per session. Compare two thumbnail treatments using click-through rate over matched windows. The AIsa source read cost $0.00. [Quarterly report](https://www.channel4.com/press/news/channel-4-trebles-viewing-tv-shows-youtube-and-digital-first-hits-channel-40) · [Featured documentary](https://www.channel4.com/programmes/the-kidnap-of-angel-lynn)

## Explain an Instagram audience change

Distinguish the change in follower count from an engagement-rate comparison.

```text
Use report-social-performance with the U.S. Government Publishing Office’s FY2025 annual
report
(https://www.govinfo.gov/content/pkg/GOVPUB-GP-9c733daaffcd5befa675d8d0a019bc5f/pdf/GOVPUB-GP-9c733daaffcd5befa675d8d0a019bc5f.pdf#page=36).
Compare Instagram follower counts with FY2024, calculate the net change and percentage, and
compare the reported engagement rate with its cited benchmark in percentage points. Suggest
two content tests.
```

![Instagram follower-stock growth and a separately labeled benchmark gap.](assets/gpo-instagram-performance-2026-12-01.png)

Test a marbling demonstration against a finished-object Reel using saves per reached account. Test voice-over against captions only using completion rate. The AIsa source read cost $0.008. [GPO annual report, “Social Media By the Numbers”](https://www.govinfo.gov/content/pkg/GOVPUB-GP-9c733daaffcd5befa675d8d0a019bc5f/pdf/GOVPUB-GP-9c733daaffcd5befa675d8d0a019bc5f.pdf#page=36)

<details>
<summary>How we chose these examples</summary>

We checked 28 candidate phrases for this workflow using U.S. English Google Search. The highest estimated average monthly volumes were “tiktok analytics” (9,900), “youtube analytics” (9,900), “instagram analytics” (4,400). The figures cover November 2025 through October 2026. Google can group close variants. The keyword lookup cost $0.09, separate from the example costs. [DataForSEO search volume](https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/) · [Google historical metrics](https://developers.google.com/google-ads/api/docs/keyword-planning/generate-historical-metrics)

</details>

## Related AIsa pages

- [AIsa Social analytics dashboard](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_analytics_dashboard)
- [Daily aggregated metrics](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_analytics_daily_metrics)
- [Connect an agent to AIsa](https://aisa.one/docs/agent-quickstart)
