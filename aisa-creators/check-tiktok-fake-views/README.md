# Check TikTok videos for inflated views

Paste a TikTok video URL to check that video, or give your agent a profile to select the most-viewed video among its ten latest posts. The detector reports a risk score out of 100 and a separate estimate of the share of views that may be inflated.

## Add the skill to your agent

Run this from your project with Node.js 22.20 or later. To target Codex, append `--agent codex`. For Claude Code, append `--agent claude-code`.

```sh
npx skills add https://github.com/AIsa-team/agent-skills/tree/main/aisa-creators/check-tiktok-fake-views
```

From a local checkout, run `npx skills add ./aisa-creators/check-tiktok-fake-views` at the repository root. [Connect your agent to AIsa](https://aisa.one/connect), then paste either prompt below.

## Which of the latest ten videos should get a closer look?

**The [December 4 Picopresso video](https://www.tiktok.com/@tannercolson/video/7715427611039501598) led the sample with 3 million views.** On December 8, 2026, three older pinned posts occupied the top of [@tannercolson’s profile](https://www.tiktok.com/@tannercolson). Reading a second page brought the sample to ten recent videos. The December 4 post had about 9.2 times the median views across those ten.

```text
Use check-tiktok-fake-views for https://www.tiktok.com/@tannercolson. First,
choose one video to check. Sort authored posts by their original publication time,
including pinned posts at their actual dates. Read enough pages to cover the latest
ten, skipping reposts and duplicate IDs. Show each date, link and view count.

Compare the most-viewed video with the sample median. Suggest a benchmark from
the caption. Stop before running the detector and explain what remains unknown.
Render one charcoal AIsa card with orange accents. Include the snapshot date and
actual AIsa cost in USD, or “unavailable”.
```

![Of ten recent videos, the December 4 Picopresso demonstration led with 3 million views. The median was 324,950.](assets/tanner-colson-video-selection-2026-12-08.png)

| Published in 2026 (UTC) | TikTok video | Feed views |
|---|---|---:|
| Dec 5 | [Coffee routine](https://www.tiktok.com/@tannercolson/video/7715932684308040991) | 2,300,000 |
| Dec 4 | [Picopresso latte art](https://www.tiktok.com/@tannercolson/video/7715427611039501598) | 3,000,000 |
| Nov 24 | [Coffee choices](https://www.tiktok.com/@tannercolson/video/7711829649701047583) | 740,900 |
| Nov 22 | [Coffee harvest](https://www.tiktok.com/@tannercolson/video/7711093090517273887) | 86,100 |
| Nov 21 | [Steaming milk](https://www.tiktok.com/@tannercolson/video/7710646266111298847) | 841,600 |
| Nov 20 | [Espresso workflow](https://www.tiktok.com/@tannercolson/video/7710259943881968909) | 23,900 |
| Nov 19 | [Coffee growing update](https://www.tiktok.com/@tannercolson/video/7709863596523605278) | 7,319 |
| Nov 13 | [Meraki gift idea](https://www.tiktok.com/@tannercolson/video/7707680131871034654) | 76,100 |
| Nov 6 | [Ninja gift guide](https://www.tiktok.com/@tannercolson/video/7705153951842225438) | 563,800 |
| Oct 29 | [Alternative milks](https://www.tiktok.com/@tannercolson/video/7702053527874538782) | 28,800 |

The feed rounds some counters. A large gap from the median tells us which video to inspect. It cannot tell us whether anyone bought views.

## Should the Picopresso video change a sponsorship decision?

**Ask for native traffic sources before basing a fee on this one video.** The [Picopresso demonstration](https://www.tiktok.com/@tannercolson/video/7715427611039501598) received a 39.31/100 risk score. The provider recommended routine monitoring and separately estimated that 30% of views could be inflated. Neither figure establishes that the creator bought views.

```text
Use check-tiktok-fake-views on this video only, with the product benchmark.
https://www.tiktok.com/@tannercolson/video/7715427611039501598

Show the provider’s risk score out of 100, risk labels, modeled share and count,
main reason and any data gaps. Explain whether to request native analytics
before a collaboration. Keep the result specific to this video.
Render one charcoal AIsa card with orange accents. Include the snapshot date and
actual AIsa cost in USD, or “unavailable”.
```

![TikHub reported 39.31 out of 100 for risk and a separate estimated 30% share of potentially inflated views. It marked the video as low risk and recommended monitoring.](assets/picopresso-video-view-check-2026-12-08.png)

The detector returned 3,032,932 views and 485 comments. Its main reason was “Multiple Anomalous Indicators.” It flagged the distribution of views (65/100) and a 0.016% comment rate against a 0.030% product benchmark. It lacked data for its “racing mechanism” check and supplied no verifiable follower history.

The provider returned `confidence_level` of `Minimal`, `is_suspicious` of `false` and a `low` recommendation risk level. “Minimal” is the provider’s risk label. Statistical confidence was unavailable.

## Related AIsa pages

- [Read how TikTok view detection works](https://aisa.one/docs/api-reference/tikhub/get_tikhub-tiktok-analytics-detect_fake_views)
- [Check Instagram engagers or YouTube commenters](https://aisa.one/docs/tasks/creators-check_audience_authenticity)
- [Understand AIsa pricing](https://aisa.one/docs/guides/pricing)
