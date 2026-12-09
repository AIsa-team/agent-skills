# Check creator authenticity

Check a public profile before agreeing to a collaboration. Instagram reports cover sampled engaged accounts. YouTube reports cover sampled commenters. For TikTok, the skill checks one video for unusual views. Each result applies only to the people or views examined.

## Add the skill to your agent

Run this from your project with Node.js 22.20 or later. To target Codex, append `--agent codex`. For Claude Code, append `--agent claude-code`.

```sh
npx skills add https://github.com/AIsa-team/agent-skills/tree/main/aisa-creators/check-creator-authenticity
```

From a local checkout, run `npx skills add ./aisa-creators/check-creator-authenticity` at the repository root. [Connect your agent to AIsa](https://aisa.one/connect), then paste the prompt below.

## What does a YouTube commenter check tell a sponsor?

**AIsa estimated a 15.08% suspicious share in the observed commenter sample for [@jameshoffmann](https://www.youtube.com/@jameshoffmann).** The December 8, 2026 report omitted the sample size. That leaves the number of flagged accounts unknown, and the estimate cannot be applied to the channel’s subscribers.

```text
Use check-creator-authenticity for https://www.youtube.com/@jameshoffmann.
Run the public YouTube audience authenticity check once and wait for the job to
finish. Report the analysis time, population, basis, estimated suspicious share
and sample size. Flag missing data and explain what a sponsor can conclude.
Suggest one next step before a coffee equipment sponsorship. Use no other checks.
Render one charcoal AIsa card with orange accents. Include the snapshot date and
actual AIsa cost in USD, or “unavailable”.
```

![The December 8 check estimated a 15.08% suspicious share among sampled YouTube commenters for @jameshoffmann. The sample size was unavailable. Subscriber authenticity was unmeasured.](assets/youtube-commenter-sample-2026-12-08.png)

The analysis ran at 08:43 UTC and the completed report arrived at 08:46 UTC. AIsa returned the channel handle and URL, with no subscriber count or statistical confidence interval. The estimate alone cannot establish that anyone bought engagement. For a sponsorship, ask for native traffic sources and watch time on recent equipment reviews. [How to read the report](references/report-contract.md)

## Related AIsa pages

- [Check a creator’s audience sample](https://aisa.one/docs/tasks/creators-check_audience_authenticity)
- [Review TikTok video views](https://aisa.one/docs/api-reference/tikhub/get_tikhub-tiktok-analytics-detect_fake_views)
- [Understand AIsa pricing](https://aisa.one/docs/guides/pricing)
