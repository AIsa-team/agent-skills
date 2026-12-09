# Find competitor creators

Find creators who disclosed a partnership with a competing brand. Compare their pitches, follow the original posts and separate evidence of a collaboration from a product mention.

## Add the skill to your agent

Run this from your project with Node.js 22.20 or later. To target Codex, append `--agent codex`. For Claude Code, append `--agent claude-code`.

```sh
npx skills add https://github.com/AIsa-team/agent-skills/tree/main/aisa-creators/find-competitor-creators
```

From a local checkout, run `npx skills add ./aisa-creators/find-competitor-creators` at the repository root. [Connect your agent to AIsa](https://aisa.one/connect), then paste the prompt below.

## Which TikTok creators disclosed a Ninja Luxe Café partnership?

**Searching without the partnership tag uncovered a third partner.** The tagged search surfaced [@coffeebae97’s retail announcement](https://www.tiktok.com/@coffeebae97/video/7705101869584092430) and [@yescoffeenodecaf’s design feature](https://www.tiktok.com/@yescoffeenodecaf/video/7710347577731943701). Only the plain product search surfaced [@tannercolson’s gift guide](https://www.tiktok.com/@tannercolson/video/7705153951842225438), even though its caption included `#NinjaPartner`.

```text
Use find-competitor-creators to study Ninja Luxe Café on TikTok. Search the US
results for “Ninja Luxe Cafe #NinjaPartner” and “Ninja Luxe Cafe” by relevance.
Use the first page of each, remove duplicate IDs, then keep posts from November
2026 in UTC. Count only captions with #NinjaPartner as confirmed for this exercise.

Link each confirmed post and show the date, public views and selling point. Which
partner would a hashtag-only search miss? Pick one format to test for a competing
espresso machine. Leave sales, fees, contacts and outreach out of this review.
Render one charcoal AIsa card with orange accents. Include the snapshot date and
actual AIsa cost in USD, or “unavailable”.
```

![Three of seven distinct November posts included #NinjaPartner. Tanner Colson’s gift guide had 563,768 views and appeared only in the untagged search.](assets/ninja-luxe-cafe-partners-2026-12-08.png)

The December 8, 2026 snapshot covered seven unique November posts across both pages. A [latte tutorial](https://www.tiktok.com/@pretentiouscoffeeco/video/7712992980352634142) mentioned the product without the requested disclosure. The sample leaves that relationship open. The view counts alone cannot establish sales.

## Related AIsa pages

- [Discover creators by topic](https://aisa.one/docs/tasks/creators-search)
- [Check creator commerce data](https://aisa.one/docs/tasks/creators-get_commerce_stats)
- [Understand AIsa pricing](https://aisa.one/docs/guides/pricing)
