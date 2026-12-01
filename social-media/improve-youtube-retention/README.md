# Improve YouTube retention

Plan a video by studying how widely watched videos in your category are structured. Once you publish, use your own YouTube retention curve to see where viewers leave or rewatch and decide which edit to test. The planning example uses public search results and works without connecting a YouTube channel.

## Add the skill to your agent

Run this from your project with Node.js 22.20 or later. To target Codex, append `--agent codex`. For Claude Code, append `--agent claude-code`.

```sh
npx skills add https://github.com/AIsa-team/agent-skills/tree/main/social-media/improve-youtube-retention
```

From this checkout, run `npx skills add ./social-media/improve-youtube-retention` at the repository root. [Connect your agent to AIsa](https://aisa.one/connect)

## How should I structure a beginner Excel pivot table video?

**Give the viewer one question to answer before introducing extra controls.** In the December 1, 2026 U.S. English search sample, 11 tutorials met the topic and length criteria. The three most-viewed from different creators all introduced the pivot or its analysis before a chart, filter, or other visual. Kevin Stratvert inserts the pivot at 2:19 and adds a chart at 9:27. Leila Gharani creates the pivot at 2:46 and adds a filter at 5:10. Kenji Explains opens with analysis and introduces visuals at 3:50. Those public chapter markers establish the sequence. Only the creators’ own analytics could show how viewers responded. [Kevin’s pivot](https://www.youtube.com/watch?v=m0wI61ahfLc&t=139s) · [Leila’s filter](https://www.youtube.com/watch?v=UsdedFoTA68&t=310s) · [Kenji’s visuals](https://www.youtube.com/watch?v=MnPVfxOTvvk&t=230s)

```text
Use improve-youtube-retention to help me film a six-minute Excel pivot table tutorial
for first-time users. I want viewers to answer “Which region sold the most?” on their own.

Search YouTube for “Excel pivot table for beginners” in U.S. English. From the first
page, keep organic, standalone tutorials lasting 6–15 minutes. Rank them by cumulative
public views, keep the highest-viewed upload per creator, and take the top three.
Show the sample size, date, views and runtime. Link to the public chapters or timed
captions behind each structural observation.

Turn one recurring choice into a six-minute outline. Give each segment a time range
and something concrete to show or say, including an opening, a first result and a
viewer exercise. Name one retention comparison I can make on my own channel after
publishing. Render one charcoal AIsa card with orange accents and the actual AIsa
cost in USD, or “unavailable”.
```

[![Six-minute beginner pivot table filming plan based on three public tutorials. Show the regional sales result, build the pivot, filter to one product, then let the viewer add a sale and refresh. AIsa cost $0.0029.](assets/excel-pivot-table-video-outline-2026-12-01.png)](assets/excel-pivot-table-video-outline-2026-12-01.pdf)

## Related AIsa pages

- [Search YouTube videos](https://aisa.one/docs/api-reference/search/get_youtube-search)
- [Read your own YouTube video retention curve](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_analytics_youtube__5a9837)
- [Get a transcript for a connected YouTube video](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_accounts_accountid_74e10b)
