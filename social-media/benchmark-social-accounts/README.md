# Benchmark social accounts

Compare public accounts side by side to see who posts what, how audiences respond, and which posts explain the difference. Bring public handles or profile URLs from Instagram, TikTok, YouTube, X, or another supported platform. You can compare accounts you don’t own. All you need for public feeds is an agent signed in to AIsa. [Supported account feeds](references/account-feeds.md)

## Add the skill to your agent

```sh
npx skills add https://github.com/AIsa-team/agent-skills/tree/main/social-media/benchmark-social-accounts
```

To try an unpublished checkout, run `npx skills add ./social-media/benchmark-social-accounts` from the repository root. Then paste any prompt below into your agent. [Connect your agent to AIsa](https://aisa.one/docs/agent-quickstart)

Each example identifies its quoted or actual AIsa cost. When you run a prompt, use the fresh quote and label the charge “unavailable” if AIsa does not return it.

## Instagram engagement rate calculator

**Which outdoor brand gets more visible interactions per follower on a typical Reel?** Compare Patagonia and The North Face using their public follower counts on the same day. The median gives each eligible Reel equal weight, even if one goes viral.

```text
Use benchmark-social-accounts to compare @patagonia and @thenorthface on Instagram. From
the first page per account, take up to 8 original Reels published 7–60 days ago. For each
Reel, calculate 100 × (visible likes + comments) / current followers. Show each account’s
median rate, usable Reels out of those sampled, and follower snapshot date. Skip Reels
with missing counts. Render one charcoal AIsa card with orange accents, one linked Reel
per account, and the actual AIsa cost in USD, or “unavailable.”
```

> **Screenshot placeholder · Instagram Reels**
>
> Capture both handles, median rates, usable Reel counts, follower snapshot date, example links, and the cost footer.

**Example cost.** AIsa quoted **$0.112** for two public profile reads and one Reels page per handle on November 30, 2026.

## Engagement rate calculator

**Which language-learning app gets more likes and comments per TikTok view?** Compare Duolingo and Babbel on the same platform. Read a caption from each account alongside its median to see what each brand asks its viewers to engage with.

```text
Use benchmark-social-accounts to compare @duolingo and @babbel on TikTok. From the first
page per account, take up to 10 original, unpinned videos published 7–60 days ago.
Calculate 100 × (likes + comments) / views per video with complete counts and positive
views. Show each account’s median rate and usable sample size. Link one video per account
and quote its caption opening if available. Use metadata only. Render one charcoal AIsa
card with orange accents and the actual AIsa cost in USD, or “unavailable.”
```

> **Screenshot placeholder · TikTok videos**
>
> Capture both per-view rates, the usable video counts, the two linked examples and their caption openings, and the cost footer.

**Example cost.** On November 30, 2026, the two first-page reads cost **$0.028** in total ($0.014 per account). The median was **9.70%** for Duolingo across three eligible videos and **3.14%** for Babbel across seven.

## YouTube channel stats

**Does the larger tech channel also draw more views on a typical recent upload?** Compare Marques Brownlee and Mrwhosetheboss using two numbers with different meanings. Subscriber count describes the channel today. Median views describe the sampled long-form videos.

```text
Use benchmark-social-accounts to compare @mkbhd and @Mrwhosetheboss on YouTube. Show
public subscriber counts as of today. From each channel’s first Videos page, compare up to
8 long-form uploads published 7–60 days ago. Exclude Shorts and livestreams. Show sample
dates, count, and median public views per upload. Link the most-viewed sampled video from
each channel. Render one charcoal AIsa card with orange accents, keeping channel totals
separate from sample metrics. Include the actual AIsa cost in USD, or “unavailable.”
```

> **Screenshot placeholder · YouTube channels**
>
> Capture the dated subscriber counts, sample sizes and dates, median views, the two linked video titles, and the cost footer.

**Example cost.** AIsa quoted **$0.056** for two channel lookups and one Videos page per channel on November 30, 2026.

<details>
<summary>How we chose these examples</summary>

We checked 50 phrases related to public account benchmarking in U.S. English Google Search. From November 2025 through October 2026, the highest estimated average monthly volumes were **2,400** for “Instagram engagement rate calculator,” **2,400** for “engagement rate calculator,” and **1,300** for “YouTube channel stats.” The first two tied. Google can group close variants, so their volumes should be read individually. We retrieved the estimates on November 30, 2026. [DataForSEO Google Ads search volume](https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/) · [Google’s historical keyword metrics](https://developers.google.com/google-ads/api/docs/keyword-planning/generate-historical-metrics)

</details>

## Related AIsa pages

- [Explore public social data and supported platforms](https://aisa.one/products/social)
- [Connect your agent to AIsa](https://aisa.one/docs/agent-quickstart)
- [Check how AIsa prices and bills API calls](https://aisa.one/docs/guides/pricing)
