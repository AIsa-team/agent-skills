# Improve YouTube retention

Decide what to trim, move or show sooner using retention checkpoints from your video. For a connected YouTube channel, the skill aligns the retention curve with timed captions when available. You can also supply your own exported evidence.

## Add the skill to your agent

```sh
npx skills add https://github.com/AIsa-team/agent-skills/tree/main/social-media/improve-youtube-retention
```

From a checkout that contains this skill, run `npx skills add ./social-media/improve-youtube-retention` at the repository root. [Connect your agent to AIsa](https://aisa.one/docs/agent-quickstart)

These examples use publicly released Studio observations. AIsa retrieved the source pages on December 1, 2026. For your own video, supply its ID and connect the channel with YouTube Analytics read access.

## Compare YouTube watch time

Did more people watching translate into longer sessions? Compare both measures for the same episode.

```text
Use improve-youtube-retention with this published source:
https://www.christianfrancis.media/theory/walmart-fashion-youtube-case-study/ Read the
published Studio case study for Beth Djalali’s Walmart video. Compare first-day and
week-one watch hours and average view duration. Keep cumulative windows labeled and
propose one edit and how to test it. Render a charcoal AIsa card with orange accents.
Label observations and suggested edits separately and report the actual AIsa cost.
```

![About 2,900 watch hours; average view duration 7:35. About 6,700 cumulative watch hours; average view duration 6:56.](assets/watch-hours-2026-12-01.png)

**AIsa reported $0.00 for the source read.** [Read the published Studio observations](https://www.christianfrancis.media/theory/walmart-fashion-youtube-case-study/)

## Compare average view duration on YouTube

How much of the extra runtime did viewers use? Compare minutes watched with the length of the upload.

```text
Use improve-youtube-retention with this published source:
https://matheusceltic.com/en/guides/youtube-retention-first-30-seconds/ Read the creator’s
published five-video study. Contrast runtime and average view duration, identify the
outlier and propose an edit with a follow-up measure. Render a charcoal AIsa card with
orange accents. Label observations and suggested edits separately and report the actual
AIsa cost.
```

![Runtimes spanned about 6–16 minutes. Their average view durations clustered between 2:28 and 2:46. The creator reported 3:48 for a story-led video. This is a hypothesis about structure, not a causal test.](assets/view-duration-2026-12-01.png)

**AIsa reported $0.00 for the source read.** [Read the published Studio observations](https://matheusceltic.com/en/guides/youtube-retention-first-30-seconds/)

## Find the steepest audience retention drop

Which part of the introduction would you change first? Compare adjacent checkpoints before proposing the cut.

```text
Use improve-youtube-retention with this published source:
https://matheusceltic.com/en/guides/youtube-retention-first-30-seconds/ Read the three
reported checkpoints for Claude Free vs Paid. Calculate adjacent drops in percentage
points, prioritize a timestamped edit, and define a measurement for the next upload.
Render a charcoal AIsa card with orange accents. Label observations and suggested edits
separately and report the actual AIsa cost.
```

![Retention moved from 81% to 59%, a 22 percentage-point drop. Retention moved from 59% to 51%, another 8 points.](assets/intro-checkpoints-2026-12-01.png)

**AIsa reported $0.00 for the source read.** This example reuses the same creator-published evidence as the preceding card. [Read the published Studio observations](https://matheusceltic.com/en/guides/youtube-retention-first-30-seconds/)

<details>
<summary>How we chose these examples</summary>

We checked 26 candidate phrases for this workflow using U.S. English Google Search. The highest estimated average monthly volumes were “youtube watch time” (260), “average view duration youtube” (210), “audience retention” (140). The figures cover November 2025 through October 2026. Google can group close variants. The keyword lookup cost $0.09, separate from the example costs. [DataForSEO search volume](https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/) · [Google historical metrics](https://developers.google.com/google-ads/api/docs/keyword-planning/generate-historical-metrics)

</details>

## Related AIsa pages

- [YouTube retention curves](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_analytics_youtube__5a9837)
- [YouTube transcripts](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_accounts_accountid_74e10b)
- [Connect your agent](https://aisa.one/docs/agent-quickstart)
