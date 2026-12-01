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
Give each a platform logo and name, the exact copy, its proposed time, and the reason
for that time.

After I approve, schedule each ready post for its own time. Return the AIsa post ID
and scheduling status for each platform, plus the actual AIsa cost in USD or “unavailable.”
```

![Three draft posts for the same Moon watch. X and LinkedIn passed validation with separate test times. Instagram has a photo placeholder and needs a connected account.](assets/moon-watch-publication-preview-2026-12-01.png)

### What the preview returned

AIsa validated the X and LinkedIn copy and their **different scheduled times in one request**, with zero issues. Instagram’s preflight flagged the missing account ID. The photo is a placeholder until the club supplies an approved image, at which point the editor can write its alt text. All three posts are awaiting approval or inputs. **Nothing was scheduled** and no post IDs were issued.

| Platform | Proposed time in New York (EST) | Why test this time? |
| --- | --- | --- |
| X | Thu, Dec 3, 2026 at 11:00 p.m. | The Friday 04:00 UTC slot averaged 7 likes plus replies from one post. The other observed slot averaged 4 from one post. |
| LinkedIn | Sat, Dec 5, 2026 at 6:00 a.m. | The Saturday 11:00 UTC slot averaged 3 reactions plus comments from one post. The other observed slot had 0 from one post. |
| Instagram | Sun, Dec 6, 2026 at 5:00 p.m. · draft only | An editorial test ahead of an evening activity. No account was connected, so no audience history was available. |

AIsa’s best-time endpoint could not quote the analytics read in this run. For the two connected accounts, the preview instead used one public feed page each, retrieved December 1. Of 20 X posts and 11 LinkedIn posts returned, two original posts per platform fell in June–November 2026 and had complete counts. The averages above group those posts by UTC weekday and hour. One post per slot is enough to suggest a test, but too little to establish a peak.

<details>
<summary>Read the exact preview copy</summary>

**X**

Take the Moon challenge: step outside with binoculars this week. Look along the line between light and dark. Which crater rim can you pick out? https://science.nasa.gov/moon/observe-the-moon-night/observe-at-home/

**LinkedIn**

Educators and club organizers, try a five-minute Moon watch with your group this week.

1. Bring binoculars outside when the Moon is visible.
2. Find the line between sunlight and shadow.
3. Ask everyone to sketch one crater rim and compare what they saw.

https://science.nasa.gov/moon/observe-the-moon-night/observe-at-home/

**Instagram**

Look at the Moon through binoculars this week and follow the line between sunlight and shadow. Long shadows bring crater rims into view. Which detail would you sketch first?

</details>

**Actual AIsa cost for the full preview was unavailable.** Itemized charges totaled $0.0095: $0.005 for drafting, $0.003 for the public X history, $0.0015 for the public LinkedIn history, and $0.00 for the source read. The connected-account and validation responses omitted settled costs. [NASA observing guide](https://science.nasa.gov/moon/observe-the-moon-night/observe-at-home/)

<details>
<summary>How we chose this example</summary>

We checked 26 candidate phrases using U.S. English Google Search estimates for November 2025 through October 2026. “Social media scheduler” averaged 135,000 searches per month, “how to schedule Instagram posts” averaged 9,900, and “schedule Instagram posts” averaged 6,600. “Instagram post scheduler” also averaged 6,600. These overlapping searches informed one workflow that covers platform-specific copy, timing, and Instagram’s media requirement. The keyword lookup cost $0.09, separate from the preview. [DataForSEO search volume](https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/) · [Google historical metrics](https://developers.google.com/google-ads/api/docs/keyword-planning/generate-historical-metrics)

</details>

## Related AIsa pages

- [Find the best times to post](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_analytics_best_time)
- [Validate a post](https://aisa.one/docs/api-reference/aisa-social/post_aisa_social_apis_v1_social_tools_validate_post)
- [Create a scheduled post](https://aisa.one/docs/api-reference/aisa-social/post_aisa_social_apis_v1_social_posts)
- [Check delivery for a submitted post](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_posts_postid)
