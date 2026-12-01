# Manage location reviews

Turn a page of customer reviews into a location brief, a reply draft, or a list of issues for the people who can act on them.

## Add the skill to your agent

Run this from your project with Node.js 22.20 or later. To target Codex, append `--agent codex`. For Claude Code, append `--agent claude-code`.

```sh
npx skills add https://github.com/AIsa-team/agent-skills/tree/main/social-media/manage-location-reviews
```

From a checkout that contains this skill, run `npx skills add ./social-media/manage-location-reviews` at the repository root. [Connect your agent to AIsa](https://aisa.one/connect)

These examples use public Google Maps reviews for two Tate galleries. In your own connected Google Business Profile or Facebook Page, the skill can also filter the unanswered queue and recheck a review before sending an approved reply. A public page alone cannot establish the inbox reply state.

## Read the latest Google reviews

See how many visitors actually left words you can act on.

```text
Use manage-location-reviews with the newest 10 public Google reviews for Tate Modern in
London. Show the date range, star distribution and how many have written feedback.
Summarize the actionable feedback in English and link to it. Render one charcoal AIsa card
with orange accents. Include the source and actual AIsa cost in USD, or “unavailable”.
```

![Of 10 Tate Modern reviews, seven had five stars, three had four stars and one contained text.](assets/tate-modern-reviews-2026-12-01.png)

The place lookup cost $0.003 and the review page cost $0.00015. The visitor wrote in Dutch. The card paraphrases their experience in English. [Read the visitor’s review](https://www.google.com/maps/reviews/data=!4m8!14m7!1m6!2m5!1sCi9DQUlRQUNvZENodHljRjlvT2xkMlpubGpSbTFETkRNMVEwbEtSbFpJWDA4M2NVRRAB!2m1!1s0x0:0x1ffc6f23e06b9be7!3m1!1s2@1:CAIQACodChtycF9oOld2ZnljRm1DNDM1Q0lKRlZIX083cUE%7C%7C?hl=en)

## Draft a Google Business review reply

Give a location manager a reply that addresses what the visitor personally experienced.

```text
Use manage-location-reviews with the newest 10 public reviews of Tate Britain. Find a
review with mixed feedback, separate firsthand experience from hearsay and draft a short
reply for visitor services. Link the review and leave the reply as a draft. Render one
charcoal AIsa card with orange accents. Include the source and actual AIsa cost in USD, or
“unavailable”.
```

![A four-star Tate Lates reviewer enjoyed the event and relayed secondhand queue concerns. The draft thanks them and routes the feedback.](assets/tate-britain-draft-2026-12-01.png)

The place lookup cost $0.003 and the review page cost $0.00015. Check the connected inbox before replying. [Read the Tate Lates review](https://www.google.com/maps/reviews/data=!4m8!14m7!1m6!2m5!1sCi9DQUlRQUNvZENodHljRjlvT2tad1h6RlZZVmRGYzJkdFNGTnhSa1UzZDFONE5tYxAB!2m1!1s0x0:0xf51fd991541028a0!3m1!1s2@1:CAIQACodChtycF9oOkZwXzFVYVdFc2dtSFNxRkU3d1N4Nmc%7C%7C?hl=en)

## Manage recurring feedback across locations

Decide which finding belongs with one gallery and which spans both.

```text
Use manage-location-reviews to compare the 10 newest public Google reviews each for Tate
Modern and Tate Britain in London. Reuse saved pages if available. Count distinct written
reviews per theme and locations represented. Suggest an owner for each theme and include
representative public links. Render one charcoal AIsa card with orange accents. Include
the source and actual AIsa cost in USD, or “unavailable”.
```

![Five of 20 reviews contained text. Free admission came up at both sites and Turner in two Tate Britain reviews.](assets/tate-location-themes-2026-12-01.png)

No additional AIsa calls. Both saved location lookups and review pages together cost $0.00630. [Tate Modern](https://www.google.com/maps/reviews/data=!4m8!14m7!1m6!2m5!1sCi9DQUlRQUNvZENodHljRjlvT2xkMlpubGpSbTFETkRNMVEwbEtSbFpJWDA4M2NVRRAB!2m1!1s0x0:0x1ffc6f23e06b9be7!3m1!1s2@1:CAIQACodChtycF9oOld2ZnljRm1DNDM1Q0lKRlZIX083cUE%7C%7C?hl=en) · [Free admission and Turner](https://www.google.com/maps/reviews/data=!4m8!14m7!1m6!2m5!1sCi9DQUlRQUNvZENodHljRjlvT2tWRlV6bEdlbU5tYVdGdFMzZDViR05tVUhJNVQxRRAB!2m1!1s0x0:0xf51fd991541028a0!3m1!1s2@1:CAIQACodChtycF9oOkVFUzlGemNmaWFtS3d5bGNmUHI5T1E%7C%7C?hl=en) · [Turner collection](https://www.google.com/maps/reviews/data=!4m8!14m7!1m6!2m5!1sCi9DQUlRQUNvZENodHljRjlvT2xkb09XaDRibkJIYzB4aVFXOWtjbGxPZUVwTk4wRRAB!2m1!1s0x0:0xf51fd991541028a0!3m1!1s2@1:CAIQACodChtycF9oOldoOWh4bnBHc0xiQW9kcllOeEpNN0E%7C%7C?hl=en) · [Tate Lates](https://www.google.com/maps/reviews/data=!4m8!14m7!1m6!2m5!1sCi9DQUlRQUNvZENodHljRjlvT2tad1h6RlZZVmRGYzJkdFNGTnhSa1UzZDFONE5tYxAB!2m1!1s0x0:0xf51fd991541028a0!3m1!1s2@1:CAIQACodChtycF9oOkZwXzFVYVdFc2dtSFNxRkU3d1N4Nmc%7C%7C?hl=en)

<details>
<summary>How we chose these examples</summary>

We checked 26 candidate phrases for this workflow using U.S. English Google Search. The highest estimated average monthly volumes were “google reviews” (368,000), “google business reviews” (5,400), “review management” (2,400). The figures cover November 2025 through October 2026. Google can group close variants. The keyword lookup cost $0.09, separate from the example costs. [DataForSEO search volume](https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/) · [Google historical metrics](https://developers.google.com/google-ads/api/docs/keyword-planning/generate-historical-metrics)

</details>

## Related AIsa pages

- [AIsa Social](https://aisa.one/docs/api-reference/aisa-social)
- [List location reviews](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_inbox_reviews)
- [Reply to a selected review](https://aisa.one/docs/api-reference/aisa-social/post_aisa_social_apis_v1_social_inbox_reviews_rev_d03901)
