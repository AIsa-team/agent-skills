# Prepare social posts

Turn one brief into platform-specific copy, an asset brief, or an editorial calendar. Bring the drafts back to your team for review before scheduling.

## Add the skill to your agent

Run this from your project with Node.js 22.20 or later. To target Codex, append `--agent codex`. For Claude Code, append `--agent claude-code`.

```sh
npx skills add https://github.com/AIsa-team/agent-skills/tree/main/social-media/prepare-social-posts
```

From a checkout that contains this skill, run `npx skills add ./social-media/prepare-social-posts` at the repository root. [Connect your agent to AIsa](https://aisa.one/connect)

These are independent astronomy-club drafts based on NASA’s public observing guides. Each example used AIsa to read one source and generate copy. The displayed drafts have been edited against that source. No channel connection is needed for this copy-only workflow.

## Write social media captions for two channels

Give each audience its own invitation while keeping the event details consistent.

```text
Use prepare-social-posts. Give one short X and one LinkedIn draft inviting people to NASA
International Observe the Moon Night on September 10, 2027. Observe at home or join a
group. Event hashtag #ObserveTheMoon. Write as a community astronomy club, never NASA. Use
NASA’s event overview as the source. Keep the copy as an unsaved draft. Public source:
https://science.nasa.gov/moon/observe-the-moon-night/overview/ Render one charcoal AIsa
card with orange accents. Include the source and actual AIsa cost in USD, or
“unavailable”.
```

![X and LinkedIn drafts invite readers to observe from home or with a group on September 10, 2027.](assets/moon-night-captions-2026-12-01.png)

The date and participation options come from the event organizer. AIsa charged $0.005 for writing and $0.00 for the source read. [NASA event overview](https://science.nasa.gov/moon/observe-the-moon-night/overview/)

## Generate an Instagram caption with an asset brief

Make the caption useful on its own and give the photo editor a specific assignment.

```text
Use prepare-social-posts. Draft one Instagram caption asking readers where to look for
lunar craters, using NASA Moon Viewing Tips. Shadows away from full Moon help distinguish
features. Invite the reader to save the tip. Also suggest an asset brief and pending
alt-text task. Reference NASA’s Moon Viewing Tips. Keep it as an unsaved draft. Public
source: https://science.nasa.gov/moon/viewing-tips/ Render one charcoal AIsa card with
orange accents. Include the source and actual AIsa cost in USD, or “unavailable”.
```

![The Instagram draft explains how shadows reveal crater rims and asks readers to save the tip.](assets/moon-crater-instagram-2026-12-01.png)

AIsa charged $0.005 for writing and $0.00 for the source read. The caption follows NASA’s guidance on viewing surface relief. [NASA Moon Viewing Tips](https://science.nasa.gov/moon/viewing-tips/)

## Build a three-day social media content calendar

Give the editor three drafts side by side, each with a space for the media it needs.

```text
Use prepare-social-posts to draft three nights of Moon observing for a community astronomy
club. Use NASA’s observing activities as the source:
https://science.nasa.gov/moon/observe-the-moon-night/observe-at-home/

Day 1 on Instagram: invite readers to look up and notice the Moon’s shape.
Day 2 on Facebook: ask readers to sketch the Moon in a journal.
Day 3 on TikTok: ask what binoculars reveal that their eyes alone missed.
Write one caption of fewer than 18 words per day. Leave dates and accounts open.

Render a wide charcoal AIsa graphic titled “Three nights of Moon observing”, with orange
accents and three equal-width cards in one horizontal row, Day 1 on the left. At the top
of each card, show the day and a pill with the platform’s logo followed by its name.
Between the pill and the caption, reserve a dashed media placeholder. Label the slots
“Your sky photo”, “Your Moon sketch”, and “Your comparison video”, respectively.
Keep each slot empty until I provide its asset, then display it in that same slot.
Put the source and actual AIsa cost in USD, or “unavailable”, in a shared footer.
```

![Three draft cards side by side. Each has a platform logo and name above a media placeholder and caption. Instagram invites a sky photo, Facebook a Moon sketch, and TikTok a binocular comparison video.](assets/moon-observing-calendar-2026-12-01.png)

AIsa charged $0.005 for the three captions and $0.00 for the source read. [NASA observing activities](https://science.nasa.gov/moon/observe-the-moon-night/observe-at-home/)

<details>
<summary>How we chose these examples</summary>

We checked 26 candidate phrases for this workflow using U.S. English Google Search. The highest estimated average monthly volumes were “social media captions” (3,600), “instagram caption generator” (2,900), “social media content calendar” (1,900). The calendar, post-template and content-creation terms tied at 1,900. We chose the calendar to illustrate a multi-day handoff. The figures cover November 2025 through October 2026. Google can group close variants. The keyword lookup cost $0.09, separate from the example costs. [DataForSEO search volume](https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/) · [Google historical metrics](https://developers.google.com/google-ads/api/docs/keyword-planning/generate-historical-metrics)

</details>

## Related AIsa pages

- [AIsa Social](https://aisa.one/docs/api-reference/aisa-social)
- [Check a post before publishing](https://aisa.one/docs/api-reference/aisa-social/post_aisa_social_apis_v1_social_tools_validate_post)
- [Check media for a platform](https://aisa.one/docs/api-reference/aisa-social/post_aisa_social_apis_v1_social_tools_validate_media)
