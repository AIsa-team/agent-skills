# Find similar creators

Give your agent a creator whose work fits the campaign. It finds related accounts, removes the original creator and checks what the candidates actually publish. Use the evidence to choose a new voice for the same topic.

## Add the skill to your agent

Run this from your project with Node.js 22.20 or later. To target Codex, append `--agent codex`. For Claude Code, append `--agent claude-code`.

```sh
npx skills add https://github.com/AIsa-team/agent-skills/tree/main/aisa-creators/find-similar-creators
```

From a local checkout, run `npx skills add ./aisa-creators/find-similar-creators` at the repository root. [Connect your agent to AIsa](https://aisa.one/connect), then paste the prompt below.

## Who teaches latte art in Spanish like Tanner Colson?

**[Javier Bermúdez](https://www.tiktok.com/@javierbermvdez) teaches the same skill in Spanish.** [Tanner Colson’s steaming lesson](https://www.tiktok.com/@tannercolson/video/7710646266111298847) starts with milk texture. Javier’s [pre-pour tip](https://www.tiktok.com/@javierbermvdez/video/7709612376949116182) and [first latte art lesson](https://www.tiktok.com/@javierbermvdez/video/7714057561879710998) take a beginner from preparing milk to pouring a design.

```text
Use find-similar-creators with https://www.tiktok.com/@tannercolson as the seed.
Find one Spanish-language TikTok creator for a beginner milk pitcher demo.
Request three Waveinflu recommendations. Remove the seed and duplicate accounts,
then check the Spanish-language match against the seed’s recent videos.

Use seven recent authored posts per profile, sorted by date. Link one teaching
example from the seed and two from the candidate with dates and views. Suggest
one demo based on the overlap. Keep this to content fit. Skip contact lookups,
audience enrichment and invitations.
Render one charcoal AIsa card with orange accents. Include the snapshot date and
actual AIsa cost in USD, or “unavailable”.
```

![Tanner Colson’s steaming tutorial had 841,600 views. Javier Bermúdez’s Spanish-language milk texture and first-pour lessons had 14,000 and 4,028 views.](assets/spanish-latte-art-tiktok-2026-12-08.png)

Waveinflu returned three distinct recommendations on December 8, 2026. It listed Spanish as Javier’s language and Spain as his account region. The two linked captions confirm the language. The comparison leaves audience overlap and buyer location open. The card includes the recommendation and both profile reads, counting the reused Tanner Colson feed once.

## Related AIsa pages

- [Find similar creators from a profile](https://aisa.one/docs/tasks/creators-find_similar)
- [Check a creator’s audience](https://aisa.one/docs/tasks/creators-get_audience)
- [Understand AIsa pricing](https://aisa.one/docs/guides/pricing)
