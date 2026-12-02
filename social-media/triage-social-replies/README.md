# Triage social replies

Find the question that needs an answer, route product feedback to its owner, and identify the comments a moderator should review. Each queue item keeps its original thread and a proposed next step.

## Add the skill to your agent

Run this from your project with Node.js 22.20 or later. To target Codex, append `--agent codex`. For Claude Code, append `--agent claude-code`.

```sh
npx skills add https://github.com/AIsa-team/agent-skills/tree/main/social-media/triage-social-replies
```

From a checkout that contains this skill, run `npx skills add ./social-media/triage-social-replies` at the repository root. [Connect your agent to AIsa](https://aisa.one/connect)

These examples use public X replies and their parent posts. A connected inbox can also supply account-scoped threads and mentions. Recheck the live thread and get approval for the target and wording before sending any response.

## Meta Business Suite not working? Triage scheduling complaints on X

**Which scheduling problem should the product team investigate first?** The clearest reply thread points to the time it took one creator to set up their first automated Instagram Reel. The creator later confirmed that auto-posting worked.

```text
Use triage-social-replies to answer a product team’s question: When people say Meta
Business Suite isn’t working, which scheduling problems should we investigate first?

Review up to 60 public English-language replies on X from the past 30 days about
scheduling Facebook or Instagram posts in Meta Business Suite. Read the parent post
and any follow-up so a problem the user already solved is marked accurately.

Rank up to three issues by what users were unable to do, how time-sensitive it was,
and how many distinct people reported it. For each, link the clearest reply, quote
the words that show the impact, and give the product team one concrete next step.
Flag any suspected cause that still needs verification.

Render one charcoal AIsa card with orange accents. Show the review dates, number
of replies reviewed, and actual AIsa cost in USD, or “unavailable.”
```

[![Meta Business Suite scheduling triage. Across 26 replies, one creator confirmed auto-posting worked after a lengthy setup. A separate original post reported a desktop scheduling error.](assets/meta-business-suite-scheduling-triage-2026-12-01.png)](assets/meta-business-suite-scheduling-triage-2026-12-01.pdf)

## Hootsuite alternatives for teams scheduling client posts

**What would make a small team switch scheduling tools?** Two people managing client work built scheduling into their own tools. The opportunity to test is whether a team can take an approved post from a client brief to the right social account without reopening the brief and scheduler side by side.

```text
Use triage-social-replies to help me decide what to build for people looking for a
Hootsuite alternative. Compare public feedback about Hootsuite, Buffer, and Sprout Social.

For each product, review up to 30 public English-language replies on X from the past
60 days about planning, approving, or publishing posts. Look for a person describing a
specific job they struggled to finish and what they did next. Give more weight to
someone who tried a workaround, paid for another tool, or switched. Read the parent
and follow-up before counting a report.

Recommend one customer group and one problem worth testing. Show how many distinct
people described it for each product, link the strongest replies, and include any
evidence that an existing feature already solves it. Propose one small test with
those users. If the evidence is thin, say what you’d need to learn before building.

Render one charcoal AIsa card with orange accents. Show the dates, replies reviewed
per product, and actual AIsa cost in USD, or “unavailable.”
```

[![Public X replies about Hootsuite alternatives. Two Buffer users built scheduling into tools for client work. The Hootsuite and Sprout Social samples yielded no firsthand reports of that specific workaround.](assets/hootsuite-alternatives-client-scheduling-2026-12-01.png)](assets/hootsuite-alternatives-client-scheduling-2026-12-01.pdf)

## Related AIsa pages

- [List commented posts](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_inbox_comments)
- [Read a comment thread](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_inbox_comments_postid)
- [Review mentions](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_inbox_mentions)
- [Reply to a selected comment](https://aisa.one/docs/api-reference/aisa-social/post_aisa_social_apis_v1_social_inbox_comments_postid)
