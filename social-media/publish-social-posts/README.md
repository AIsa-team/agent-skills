# Publish social posts

Turn one source into posts that fit each platform, choose a publication time for each account, and schedule the approved versions. AIsa can validate the post and media before submission and report each destination’s delivery status afterward.

## Add the skill to your agent

Run this from your project with Node.js 22.20 or later. To target Codex, append `--agent codex`. For Claude Code, append `--agent claude-code`.

```sh
npx skills add https://github.com/AIsa-team/agent-skills/tree/main/social-media/publish-social-posts
```

From a checkout that contains this skill, run `npx skills add ./social-media/publish-social-posts` at the repository root. [Connect your agent to AIsa](https://aisa.one/connect)

## One Moon watch, three platforms

A community astronomy club wants people to try a five-minute Moon watch this week. Use one NASA guide to write a challenge for X, a group activity for LinkedIn, and a photo caption for Instagram. Review the copy and its proposed times together before approving the campaign.

```text
Use publish-social-posts to turn NASA’s Observe the Moon at Home guide into a campaign
for our community astronomy club. The goal is to get people outside to try one observing
activity this week.
https://science.nasa.gov/moon/observe-the-moon-night/observe-at-home/

Adapt the same activity for three platforms:

- X: Write one post within 280 characters. Lead with an observing challenge and include
  the guide link.
- LinkedIn: Write a short post for educators and club organizers. Give them three steps
  for running the activity with a group, then link to the guide.
- Instagram: Write a photo caption that tells readers what to look for and ends with a
  question. Include alt text for the selected image. If I haven’t supplied an approved
  photo, show a labeled placeholder and keep Instagram in draft.

Use AIsa’s best-time-to-post analytics for each connected account to choose distinct
publication times over the next seven days. Show each date and time in America/New_York,
with the historical average engagement and post count behind the choice when available.
If an account has too little history, label its proposed time as a test.

Validate each post. Show me one charcoal AIsa preview with three side-by-side cards.
In each card’s name pill, place the platform logo to the left of its name and center
them vertically on the same row. Show the exact copy, proposed time, and reason for it.

After I approve, schedule each ready post for its own time. Return the AIsa post ID
and scheduling status for each platform, plus the actual AIsa cost in USD or “unavailable.”
```

![Moon watch schedule preview. X passed validation for Thursday at 11 p.m. EST and LinkedIn for Saturday at 6 a.m. EST. Instagram remains a draft awaiting a connected account and an approved photo.](assets/moon-watch-platform-schedule-2026-12-01.png)

<details>
<summary>How we chose this example</summary>

We checked 26 candidate phrases using U.S. English Google Search estimates for November 2025 through October 2026. “Social media scheduler” averaged 135,000 searches per month, “how to schedule Instagram posts” averaged 9,900, and “schedule Instagram posts” averaged 6,600. “Instagram post scheduler” also averaged 6,600. These overlapping searches informed one workflow that covers platform-specific copy, timing, and Instagram’s media requirement. The keyword lookup cost $0.09, separate from the preview. [DataForSEO search volume](https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/) · [Google historical metrics](https://developers.google.com/google-ads/api/docs/keyword-planning/generate-historical-metrics)

</details>

## Related AIsa pages

- [Find the best times to post](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_analytics_best_time)
- [Validate a post](https://aisa.one/docs/api-reference/aisa-social/post_aisa_social_apis_v1_social_tools_validate_post)
- [Create a scheduled post](https://aisa.one/docs/api-reference/aisa-social/post_aisa_social_apis_v1_social_posts)
- [Check delivery for a submitted post](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_posts_postid)
