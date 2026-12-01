# Find social conversations

Find people who describe a need in their own words on X. Your agent returns dated public threads, the reason each one fits, and a useful contribution you could make.

## Add the skill to your agent

Run this from your project with Node.js 22.20 or later. To target Codex, append `--agent codex`. For Claude Code, append `--agent claude-code`.

```sh
npx skills add https://github.com/AIsa-team/agent-skills/tree/main/social-media/find-social-conversations
```

From a checkout that contains this skill, run `npx skills add ./social-media/find-social-conversations` at the repository root. [Connect your agent to AIsa](https://aisa.one/connect)

The cards use the first page of each English-language X search, retrieved December 1, 2026. The returned page sizes varied. Each search had more pages available.

## Twitter advanced search

Which keyboard threads would welcome a concrete answer? Look for a buyer naming a constraint.

```text
Use find-social-conversations. Search the first page of X in Latest order with this
literal query: "mechanical keyboard" (recommend OR recommendations) lang:en
-filter:retweets since:2026-11-01 until:2026-12-01. Request 15 results. Find two genuine
keyboard buyers, identify their constraints and suggest one helpful reply. Link the posts,
include dates and report the actual AIsa cost on a charcoal card with orange accents.
```

![Needs an easier-to-press, lower-profile replacement for a failing keyboard. Wants a mechanical keyboard that makes less noise.](assets/keyboard-recommendations-2026-12-01.png)

**Actual AIsa cost was $0.0015.** [@PotariVT’s post](https://x.com/PotariVT/status/2125110058174329210) · [@FukooLoverr’s post](https://x.com/FukooLoverr/status/2119221978607370360)

## Social listening tools

What stood out to someone actually comparing listening tools? Separate a buyer’s account from vendor promotion.

```text
Use find-social-conversations. Search the first page of X in Latest order with this
literal query: "social listening" ("looking for" OR recommend OR recommendations) lang:en
-filter:retweets since:2026-06-01 until:2026-12-01. Request 15 results. Find a firsthand
buyer comparing listening tools. Identify the decision and one evidence-based
contribution. Link the posts, include dates and report the actual AIsa cost on a charcoal
card with orange accents.
```

![A buyer comparing Octolens and Buska noticed nearly identical customer-logo layouts. Offer dated links to each vendor’s customer evidence and coverage terms. The similar layouts alone do not establish a business relationship.](assets/listening-tool-shortlist-2026-12-01.png)

**Actual AIsa cost was $0.0030.** [@BenjaminHouy’s post](https://x.com/BenjaminHouy/status/2090070958333735254)

## Social listening

Which comments about Bluesky describe an actionable need? Check which product the author wants to change.

```text
Use find-social-conversations. Search the first page of X in Latest order with this
literal query: Bluesky ("I wish" OR "please add") lang:en -filter:retweets
since:2026-11-01 until:2026-12-01. Request 15 results. Select two relevant posts. Separate
a migration pain from a feature another platform could learn from. Link the posts, include
dates and report the actual AIsa cost on a charcoal card with orange accents.
```

![@iHideOutOnX wanted to bring existing followers to Bluesky. @Shanemychal cited Bluesky as the example of list-based blocking they wanted elsewhere.](assets/bluesky-feedback-2026-12-01.png)

**Actual AIsa cost was $0.0030.** [@iHideOutOnX’s post](https://x.com/iHideOutOnX/status/2126949939875877204) · [@Shanemychal’s post](https://x.com/Shanemychal/status/2126524167109451849)

<details>
<summary>How we chose these examples</summary>

We checked 30 candidate phrases for this workflow using U.S. English Google Search. The highest estimated average monthly volumes were “twitter advanced search” (18,100), “social listening tools” (3,600), “social listening” (1,900). “Social media listening” also received 1,900. The figures cover November 2025 through October 2026. Google can group close variants. The keyword lookup cost $0.09, separate from the example costs. [DataForSEO search volume](https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/) · [Google historical metrics](https://developers.google.com/google-ads/api/docs/keyword-planning/generate-historical-metrics)

</details>

## Related AIsa pages

- [Advanced search on X through AIsa](https://aisa.one/docs/api-reference/twitter/get_twitter-tweet-advanced-search)
- [Explore public social data](https://aisa.one/products/social)
- [AIsa usage and pricing](https://aisa.one/docs/guides/pricing)
