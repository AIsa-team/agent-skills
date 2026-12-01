# Publish social posts

Schedule an approved post, publish it to selected accounts, and track delivery by destination. Ask for a preview when you want to check the timing, media, and account selection first.

## Add the skill to your agent

```sh
npx skills add https://github.com/AIsa-team/agent-skills/tree/main/social-media/publish-social-posts
```

From a checkout that contains this skill, run `npx skills add ./social-media/publish-social-posts` at the repository root. [Connect your agent to AIsa](https://aisa.one/docs/agent-quickstart)

All three examples use a community astronomy club’s sample campaign for NASA’s September 10, 2027 event. The cards show actual validator responses. A scheduling receipt requires a separate submission, and delivery requires a platform confirmation. [Public event brief](https://science.nasa.gov/moon/observe-the-moon-night/overview/)

## Preview a multi-channel social media schedule

Check two destinations and one local time before committing to a schedule.

```text
Use publish-social-posts in preview mode. Validate this single post for my connected X and
LinkedIn on September 9, 2027 at noon America/New_York: “Look up with us on September 10
for International Observe the Moon Night. You can observe from home or join a local group.
#ObserveTheMoon” Show the UTC time, both destinations and the validator result. Stop before
submission.
```

![Two-destination schedule preview with the converted time and a successful validation.](assets/cross-channel-schedule-2026-12-01.png)

AIsa validated the combined payload and returned no charge field. The cost is unavailable. [Post validation reference](https://aisa.one/docs/api-reference/aisa-social/post_aisa_social_apis_v1_social_tools_validate_post)

## Check an Instagram photo before scheduling

Find out whether the actual image URL passes the platform media check.

```text
Use publish-social-posts in preview mode. Validate NASA’s first-quarter Moon photo for
Instagram using this direct URL:
https://assets.science.nasa.gov/dynamicimage/assets/science/psd/lunar-science/internal_resources/367/first-quarter.jpg?w=640&h=613&fit=clip
Show any media issues and tell me what still needs checking before the post can be
scheduled.
```

![A real Instagram compatibility check for a public Moon image.](assets/instagram-photo-check-2026-12-01.png)

AIsa returned no charge field for the media check. [NASA image](https://assets.science.nasa.gov/dynamicimage/assets/science/psd/lunar-science/internal_resources/367/first-quarter.jpg?w=640&h=613&fit=clip) · [NASA observing guide](https://science.nasa.gov/moon/observe-the-moon-night/observe-at-home/)

## Diagnose a blocked Instagram schedule

Give the editor the exact missing input before sending them back to revise the photo or copy.

```text
Use publish-social-posts to preview an Instagram post with the NASA photo from the
preceding example, caption “Look up with us on September 10 for International Observe the
Moon Night. #ObserveTheMoon”, and September 9, 2027 at noon America/New_York. No Instagram
destination is selected. Report the actual validation issue and next step. Do not submit.
```

![Blocked Instagram preflight naming the missing connected destination.](assets/instagram-schedule-blocker-2026-12-01.png)

The validator flagged `platforms[0].accountId`. AIsa returned no charge field. [Post validation reference](https://aisa.one/docs/api-reference/aisa-social/post_aisa_social_apis_v1_social_tools_validate_post)

<details>
<summary>How we chose these examples</summary>

We checked 26 candidate phrases for this workflow using U.S. English Google Search. The highest estimated average monthly volumes were “social media scheduler” (135,000), “how to schedule instagram posts” (9,900), “schedule instagram posts” (6,600). Two Instagram scheduling phrases overlap. We used one for checking the photo and one for checking the full scheduled post. “Instagram post scheduler” also received 6,600. The figures cover November 2025 through October 2026. Google can group close variants. The keyword lookup cost $0.09, separate from the example costs. [DataForSEO search volume](https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/) · [Google historical metrics](https://developers.google.com/google-ads/api/docs/keyword-planning/generate-historical-metrics)

</details>

## Related AIsa pages

- [Validate a post](https://aisa.one/docs/api-reference/aisa-social/post_aisa_social_apis_v1_social_tools_validate_post)
- [Preview upcoming slots](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_queue_preview)
- [Create a scheduled post](https://aisa.one/docs/api-reference/aisa-social/post_aisa_social_apis_v1_social_posts)
- [Check delivery for a submitted post](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_posts_postid)
