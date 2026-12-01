# Benchmark social accounts

Compare public accounts side by side to see who posts what, how audiences respond, and which posts explain the difference. Bring public handles or profile URLs from Instagram, TikTok, YouTube, X, or another supported platform. You can compare accounts you don’t own. All you need for public feeds is an agent signed in to AIsa. [Supported account feeds](references/account-feeds.md)

## Add the skill to your agent

Run this from your project with Node.js 22.20 or later. To target Codex, append `--agent codex`. For Claude Code, append `--agent claude-code`.

```sh
npx skills add https://github.com/AIsa-team/agent-skills/tree/main/social-media/benchmark-social-accounts
```

To try an unpublished checkout, run `npx skills add ./social-media/benchmark-social-accounts` from the repository root. Then paste any prompt below into your agent. [Connect your agent to AIsa](https://aisa.one/connect)

The screenshots show results from November 30, 2026. The cost below each one is the actual charge for the AIsa reads used in that comparison.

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

![Instagram Reels median engagement per follower. Patagonia scored 0.0698% across seven Reels and The North Face scored 0.0326% across six.](assets/instagram-reels-patagonia-the-north-face-2026-11-30.png)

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

![TikTok median engagement per view. Duolingo scored 9.70% across three videos and Babbel scored 3.14% across seven.](assets/tiktok-duolingo-babbel-2026-11-30.png)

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

![MKBHD had 21.5M subscribers and 12.15M median views across eight uploads. Mrwhosetheboss had 23.1M subscribers and 12.00M median views across six.](assets/youtube-mkbhd-mrwhosetheboss-2026-11-30.png)

## Related AIsa pages

- [Explore public social data and supported platforms](https://aisa.one/products/social)
- [Connect your agent to AIsa](https://aisa.one/connect)
- [Check how AIsa prices and bills API calls](https://aisa.one/docs/guides/pricing)
