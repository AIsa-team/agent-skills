# Find creators by keyword

Start with the words a buyer would type. Your agent finds matching posts, groups them by author and shows who returns to the topic. A post that appears in two searches counts once.

## Add the skill to your agent

Run this from your project with Node.js 22.20 or later. To target Codex, append `--agent codex`. For Claude Code, append `--agent claude-code`.

```sh
npx skills add https://github.com/AIsa-team/agent-skills/tree/main/aisa-creators/find-creators-by-keyword
```

From a local checkout, run `npx skills add ./aisa-creators/find-creators-by-keyword` at the repository root. [Connect your agent to AIsa](https://aisa.one/connect), then paste the prompt below.

## Who keeps posting about home espresso setups?

**Two searches returned 27 results covering 22 distinct posts from 17 creators.** On December 8, 2026, four accounts appeared with multiple posts. For a countertop accessory, the strongest leads covered two different problems. [@lillianaarianne](https://www.tiktok.com/@lillianaarianne) showed how to make refills easier. [@lodyngen](https://www.tiktok.com/@lodyngen) documented the tools and furniture that fit in a coffee station.

```text
Use find-creators-by-keyword for a compact espresso accessory. Search TikTok for
“home espresso bar” and “espresso station setup” in the US, sorted by relevance.
Read one page per phrase. Deduplicate by post ID and count distinct authors and
authors with multiple posts. Include photo posts. Shortlist two accounts with at
least two videos each about arranging a coffee station or using its accessories.
Link the posts with dates and views. Show which query found each one. Stop at
content fit, before audience research, contact lookup or outreach.

Render one charcoal AIsa card with orange accents. Include the snapshot date and
actual AIsa cost in USD, or “unavailable”.
```

![Two TikTok searches returned 22 unique posts. @lillianaarianne had three distinct coffee station videos and @lodyngen had two.](assets/espresso-station-keyword-matches-2026-12-08.png)

The [refill tip](https://www.tiktok.com/@lillianaarianne/video/7609733002880355615) appeared in both searches. “Home espresso bar” also found the [fall setup](https://www.tiktok.com/@lillianaarianne/video/7684292449123962143). “Espresso station setup” found the [coffee bar addition](https://www.tiktok.com/@lillianaarianne/video/7673214499020655903), [tamping tools](https://www.tiktok.com/@lodyngen/video/7601270521979833631) and [cabinet layout](https://www.tiktok.com/@lodyngen/video/7602772422579719455). The US setting localizes the search. Audience geography is still unknown.

## Related AIsa pages

- [Search for creators by topic](https://aisa.one/docs/tasks/creators-search)
- [Check a creator’s audience](https://aisa.one/docs/tasks/creators-get_audience)
- [Understand AIsa pricing](https://aisa.one/docs/guides/pricing)
