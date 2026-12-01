# Triage social replies

Find the question that needs an answer, route product feedback to its owner, and identify the comments a moderator should review. Each queue item keeps its original thread and a proposed next step.

## Add the skill to your agent

Run this from your project with Node.js 22.20 or later. To target Codex, append `--agent codex`. For Claude Code, append `--agent claude-code`.

```sh
npx skills add https://github.com/AIsa-team/agent-skills/tree/main/social-media/triage-social-replies
```

From a checkout that contains this skill, run `npx skills add ./social-media/triage-social-replies` at the repository root. [Connect your agent to AIsa](https://aisa.one/connect)

The examples use public comments and parent posts. A connected inbox can also supply account-scoped threads and mentions. Public search covers only the returned page. Recheck the live thread and get approval for the target and wording before sending any response.

## Find the Instagram comment that needs an answer

Pick out a concrete question in a thread full of reactions.

```text
Use triage-social-replies on Channel 4’s Jonnie Peacock Reel
(https://www.instagram.com/reel/C_clmGQMttK/). Read one page of top public comments. Show
how many you reviewed, pick a factual question for the sports editor and draft a reply
using the Diamond League’s official format guide. Render one charcoal AIsa card with
orange accents. Include the source and actual AIsa cost in USD, or “unavailable”.
```

![One of 14 top comments asked what the Diamond League is. The suggested reply explains the series and its final.](assets/instagram-comment-queue-2026-12-01.png)

The AIsa comment page cost $0.042. Selected comment ID `17996125406688142`. [Original Reel and comments](https://www.instagram.com/reel/C_clmGQMttK/) · [Diamond League format](https://www.diamondleague.com/about/rules-format/)

## Triage social media comments for customer support

Separate an open product question from a concern the same person has already corrected.

```text
Use triage-social-replies on one page of public English replies to @firefox on X. In the
VPN discussions, identify one question about the allowance and check whether a user
followed up on an authenticity concern. Read the parent posts and draft only the useful
reply. For the archived example, use https://x.com/i/status/2125656007825117360 and
https://x.com/i/status/2127554988649873451. Render one charcoal AIsa card with orange
accents. Include the source and actual AIsa cost in USD, or “unavailable”.
```

![The monthly VPN allowance question merits a factual reply. A different commenter had already corrected their concern about the ad.](assets/firefox-support-queue-2026-12-01.png)

AIsa charged $0.003 for the search and $0.00030 for two parent lookups. [Allowance question](https://x.com/i/status/2125656007825117360) · [Initial concern](https://x.com/i/status/2127554988649873451) · [Follow-up](https://x.com/i/status/2127555691673952465) · [Mozilla’s official answer](https://support.mozilla.org/en-US/kb/built-in-vpn)

## Separate moderation decisions from product feedback

Preserve actionable criticism even when another reply in the conversation needs policy review.

```text
Use triage-social-replies on these two public replies to Firefox’s mascot announcement:
https://x.com/i/status/2126367540993466495 and https://x.com/i/status/2125634158185619628.
Read the parent, route the redesign feedback and flag any conduct issue for a human. Give
one optional reply draft. Leave the thread untouched. Render one charcoal AIsa card with
orange accents. Include the source and actual AIsa cost in USD, or “unavailable”.
```

![Two critical replies on the mascot thread were routed separately to product feedback and human moderation.](assets/firefox-moderation-review-2026-12-01.png)

The saved reply page came from the preceding example. The additional AIsa parent lookup cost $0.00015. [Parent post](https://x.com/firefox/status/2119847213828579413) · [Product feedback](https://x.com/i/status/2126367540993466495) · [Reply for review](https://x.com/i/status/2125634158185619628)

<details>
<summary>How we chose these examples</summary>

We checked 28 candidate phrases for this workflow using U.S. English Google Search. The highest estimated average monthly volumes were “instagram comments” (8,100), “social media comments” (720), “social media moderation” (590). “Twitter customer service” tied with “social media moderation” at 590. The second example also covers customer service on X. The figures cover November 2025 through October 2026. Google can group close variants. The keyword lookup cost $0.09, separate from the example costs. [DataForSEO search volume](https://docs.dataforseo.com/v3/keywords_data/google_ads/search_volume/live/) · [Google historical metrics](https://developers.google.com/google-ads/api/docs/keyword-planning/generate-historical-metrics)

</details>

## Related AIsa pages

- [List commented posts](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_inbox_comments)
- [Read a comment thread](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_inbox_comments_postid)
- [Review mentions](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_inbox_mentions)
- [Reply to a selected comment](https://aisa.one/docs/api-reference/aisa-social/post_aisa_social_apis_v1_social_inbox_comments_postid)
