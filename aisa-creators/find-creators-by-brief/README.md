# Find creators from a campaign brief

Describe the product, the buyer and what you want the viewer to learn. Your agent turns that brief into a search, checks recent posts and drafts an invitation you can review before contacting anyone.

## Add the skill to your agent

Run this from your project with Node.js 22.20 or later. To target Codex, append `--agent codex`. For Claude Code, append `--agent claude-code`.

```sh
npx skills add https://github.com/AIsa-team/agent-skills/tree/main/aisa-creators/find-creators-by-brief
```

From a local checkout, run `npx skills add ./aisa-creators/find-creators-by-brief` at the repository root. [Connect your agent to AIsa](https://aisa.one/connect), then paste the prompt below.

## Who should demonstrate a compact espresso scale?

**Start with [@thebaristagame](https://www.tiktok.com/@thebaristagame) for a side-by-side test.** The account compared a [roughly €30 mini scale](https://www.tiktok.com/@thebaristagame/video/7714383983332609313) and reviewed a [Bluetooth model under €100](https://www.tiktok.com/@thebaristagame/video/7712868602436652327). For a lesson on weighing beans, [@brevo.coffee’s single-dosing explainer](https://www.tiktok.com/@brevo.coffee/video/7715890341555047713) makes a stronger starting point.

```text
Use find-creators-by-brief. We’re launching a compact espresso scale for
German-speaking home baristas. We want a comparison that shows whether the scale
fits under a cup on a small drip tray. Search TikTok for “home espresso tutorials”
with a limit of three creators. Read their latest seven posts each by original
date. Pick two with German-language captions about scales or weighing beans.

Show followers from discovery, mean views and 100 × sum(likes + comments) /
sum(views) for each seven-post sample. Link the evidence and pick one creator.
Write a short invitation in German for that creator. Use public profile links
only. Skip audience and email lookups, and leave the invitation unsent.
Render one charcoal AIsa card with orange accents. Include the snapshot date and
actual AIsa cost in USD, or “unavailable”.
```

![TheBaristaGame averaged 888 views and covered two espresso scales. BREVO averaged 2,069 views and explained weighing beans. Both samples covered seven videos.](assets/espresso-scale-creator-brief-2026-12-08.png)

The December 8, 2026 search also returned [@\_more\_espresso](https://www.tiktok.com/@_more_espresso). Recent captions from that account focused on [morning espresso](https://www.tiktok.com/@_more_espresso/video/7716508690936827158) and [coffee offers](https://www.tiktok.com/@_more_espresso/video/7715394473517255958). The captions establish language and subject matter. Audience location still needs checking.

**Draft for @thebaristagame · Passt die Waage unter die Tasse?**

> Hallo! Dein Vergleich der Maestri House Mini hat uns auf eine Idee gebracht. Würdest du unsere kompakte Espressowaage auf einer kleinen Abtropfschale testen? Uns interessiert, ob unter dem Siebträger noch Platz für die Tasse bleibt und ob man das Display beim Bezug gut ablesen kann. Hättest du Lust darauf? Wie sehen deine Konditionen aus?

## Related AIsa pages

- [Discover creators by topic](https://aisa.one/docs/tasks/creators-search)
- [Look up a business contact](https://aisa.one/docs/tasks/creators-find_contact)
- [Understand AIsa pricing](https://aisa.one/docs/guides/pricing)
