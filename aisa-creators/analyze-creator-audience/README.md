# Analyze a creator’s audience

Check whether a creator reaches the buyers you want. Compare the audience reports with recent posts, see who each source measured and turn the evidence into a campaign idea.

## Add the skill to your agent

Run this from your project with Node.js 22.20 or later. To target Codex, append `--agent codex`. For Claude Code, append `--agent claude-code`.

```sh
npx skills add https://github.com/AIsa-team/agent-skills/tree/main/aisa-creators/analyze-creator-audience
```

From a local checkout, run `npx skills add ./aisa-creators/analyze-creator-audience` at the repository root. [Connect your agent to AIsa](https://aisa.one/connect), then paste either prompt below.

## Does Tanner Colson reach US coffee buyers aged 25–34?

**The report gives two percentages, but it can’t tell us how many followers meet both criteria.** On December 8, 2026, one source put 35.43% of [Tanner Colson’s TikTok followers](https://www.tiktok.com/@tannercolson) in the US and 30.93% in the 25–34 age band. It supplied neither a joint breakdown nor a sample size or date range. A second source reported 10.15% US without identifying the population.

```text
Use analyze-creator-audience for https://www.tiktok.com/@tannercolson. We sell a
compact espresso machine to US buyers aged 25–34. Get the AIsa audience report.
Show each source’s US share, measured population and 25–34 share if available. Can we
measure the overlap? Keep sources separate and call out missing sample details.

Use the latest seven authored TikTok posts by publication date. Report median
views and 100 × sum(likes + comments) / sum(views). Link two videos
that support a specific product demo. What should we verify before booking?
Render one charcoal AIsa card with orange accents. Include the snapshot date and
actual AIsa cost in USD, or “unavailable”.
```

![The follower report put 35.43% in the US and 30.93% at ages 25–34. Their overlap was unavailable. Seven TikTok videos had 740,900 median views.](assets/tanner-colson-tiktok-audience-2026-12-08.png)

[A portable espresso maker](https://www.tiktok.com/@tannercolson/video/7715427611039501598) drew 3 million views and [a milk-steaming tutorial](https://www.tiktok.com/@tannercolson/video/7710646266111298847) drew 841,600. For a small kitchen, try a one-counter demonstration from pulling the shot to pouring a heart. Ask for a country-by-age breakdown from native analytics before committing to a US reach target.

## Which countries appear most often in a location sample?

A separate TikTok location lookup on December 8 returned 330 observations across 88 country entries for the same handle. The US led with 33. This lookup did not identify the population or collection period, so use it to pick markets for follow-up research.

```text
Use analyze-creator-audience for @tannercolson on TikTok. For a quick first pass,
use only the TikTok profile audience location lookup. Sum the country counts,
rank the top three markets and show their reported shares. State whether the
source identifies the population or time window. Skip additional lookups.
Render one charcoal AIsa card with orange accents. Include the snapshot date and
actual AIsa cost in USD, or “unavailable”.
```

![Of 330 location observations, 33 were in the United States, 28 in Mexico and 17 in Indonesia. The population and collection dates were unspecified.](assets/tanner-colson-location-sample-2026-12-08.png)

## Related AIsa pages

- [Read creator audience reports](https://aisa.one/docs/tasks/creators-get_audience)
- [Check the authenticity of an audience sample](https://aisa.one/docs/tasks/creators-check_audience_authenticity)
- [Understand AIsa pricing](https://aisa.one/docs/guides/pricing)
