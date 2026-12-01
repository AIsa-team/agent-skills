# YouTube Search

Find a video from a half-remembered detail, see how creators frame a topic, or build a watchlist that fits the time you have. Give your agent a query, a country, and any selection criteria. It returns links to public YouTube results and keeps their original search positions so you can see what surfaced first.

## Add the skill to your agent

Run this from your project with Node.js 22.20 or later. To target Codex, append `--agent codex`. For Claude Code, append `--agent claude-code`.

```sh
npx skills add https://github.com/AIsa-team/agent-skills/tree/main/social-media/youtube-search
```

To try the version in this checkout, run `npx skills add ./social-media/youtube-search` from the repository root. Sign in to AIsa through your agent, then paste a prompt below. [Connect your agent to AIsa](https://aisa.one/connect)

The cards show U.S. English YouTube results retrieved on November 30, 2026. Each example used one search page. Ranks and cumulative view counts can change.

## YouTube video finder

**I remember someone sending garlic bread into space and tasting it afterward. Which video was it?** Two results from Tom Scott fit the spaceflight clue. The title and runtime distinguish the five-minute film from more than two hours of unedited flight footage.

```text
Use youtube-search to find a video I remember: someone sent garlic bread to the edge of
space and then ate it. Search “garlic bread sent to the edge of space” on YouTube in US
English. From the first page, link the strongest match and the closest alternative.
Show the original search rank, title, channel, runtime and public views for each.
Explain which clue points to the match. Render one charcoal AIsa card with orange
accents and the actual AIsa cost in USD.
```

![Tom Scott’s 5:24 garlic-bread film ranked first. His 2:39:29 unedited flight footage ranked second.](assets/youtube-video-finder-2026-11-30.png)

**Actual AIsa cost was $0.0029.** [Watch the five-minute film](https://www.youtube.com/watch?v=c8W-auqg024) · [Watch the unedited flight footage](https://www.youtube.com/watch?v=YKAblynZYhI)

## YouTube video ideas

**What could I film about balcony gardening that adds something to the existing results?** Start with the promises viewers see in the titles. In the first eight, creators repeatedly offered help getting started or growing more food in a small space. A budget-and-deadline experiment gives the next video a specific question to answer.

```text
Use youtube-search to help me plan a video for first-time balcony gardeners. Search
“balcony vegetable garden for beginners” on YouTube in US English. Read the first
eight unique organic video titles, skipping Shorts shelves and ads. Find two recurring
angles and link two examples of each with their original search positions. Pitch one
question these eight titles leave open. Render one charcoal AIsa card with orange
accents and the actual AIsa cost in USD.
```

![Two recurring title angles were beginner setup and high yields in small spaces. The proposed experiment asks what $30 can grow on a balcony in 30 days.](assets/youtube-video-ideas-2026-11-30.png)

**Actual AIsa cost was $0.0029.** The setup examples came from [Epic Gardening](https://www.youtube.com/watch?v=YnCTNF_s4vY) and [Balconia Garden](https://www.youtube.com/watch?v=uEJ5WahSnFM). The harvest examples came from [Exploring Alternatives](https://www.youtube.com/watch?v=Vx4UwjKCW5Q) and [Playing in Dirt](https://www.youtube.com/watch?v=S1C_XmNF6AM).

## Find YouTube videos

**I have ten minutes before a meeting. Which beginner Excel pivot-table tutorial can I finish?** Set a limit on the displayed runtime and keep one result per teacher. This gives you a choice between a three-minute introduction and two longer walkthroughs that still fit the break.

```text
Use youtube-search to find a beginner Excel pivot-table tutorial I can finish in under
10 minutes. Search “Excel pivot table for beginners” on YouTube in US English. From
the first page, link the first three organic videos under 10:00 from different channels.
Skip Shorts shelves and ads. Keep the original search order and show each title,
channel, position and runtime. Point out the shortest option. Render one charcoal
AIsa card with orange accents and the actual AIsa cost in USD.
```

![Three pivot-table tutorials in search order: Kevin Stratvert at 8:36, Excel University at 9:59, and Excel Campus at 3:13.](assets/find-youtube-videos-2026-11-30.png)

**Actual AIsa cost was $0.0029.** [Kevin Stratvert’s step-by-step tutorial](https://www.youtube.com/watch?v=dvbLrwD2SpA) · [Excel University’s beginner tutorial](https://www.youtube.com/watch?v=Vj8SNnat2FA) · [Excel Campus’s three-minute explanation](https://www.youtube.com/watch?v=F9WgF1K_K2g)

<details>
<summary>How we chose these examples</summary>

We checked 50 phrases about finding YouTube videos, channels and playlists or researching content ideas. The three highest estimated average monthly search volumes were **14,800** for “YouTube video finder,” **3,600** for “YouTube video ideas,” and **3,600** for “find YouTube videos.” Google Ads can group close variants, so read each estimate individually. These are U.S. English **Google Search** estimates for November 2025 through October 2026. The cards use separate, topic-specific queries on **YouTube**. The November 30 keyword lookup cost **$0.09**. [DataForSEO search-volume method](https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/) · [Google’s historical keyword metrics](https://developers.google.com/google-ads/api/docs/keyword-planning/generate-historical-metrics)

</details>

## Related AIsa pages

- [Search YouTube videos with AIsa](https://aisa.one/docs/api-reference/search/get_youtube-search)
- [Explore AIsa’s public social data](https://aisa.one/products/social)
- [Connect your agent to AIsa](https://aisa.one/connect)
- [Understand AIsa pricing](https://aisa.one/docs/guides/pricing)
