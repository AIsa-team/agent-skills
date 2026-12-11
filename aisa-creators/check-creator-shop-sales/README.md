# Check creator shop sales

Review a creator’s TikTok Shop sales before offering an affiliate deal. Choose a marketplace and reporting period to see which products sold, how much gross merchandise value (GMV) came from videos or livestreams, and what to ask before making an offer.

## Add the skill to your agent

Run this from your project with Node.js 22.20 or later. To target Codex, append `--agent codex`. For Claude Code, append `--agent claude-code`.

```sh
npx skills add https://github.com/AIsa-team/agent-skills/tree/main/aisa-creators/check-creator-shop-sales
```

From a local checkout, run `npx skills add ./aisa-creators/check-creator-shop-sales` at the repository root. [Connect your agent to AIsa](https://aisa.one/connect), then paste the prompt below.

## Would a glassware account be a good affiliate for a coffee machine?

**One two-glass set accounted for 66.2% of [@flurglassware’s](https://www.tiktok.com/@flurglassware) reported GMV.** In the US TikTok Shop snapshot from December 8, 2026, Kalodata attributed $28,242 of $42,665.37 to the FLUR Iced Coffee Glasses set. All five listings we checked were FLUR products. Ask whether the account promotes outside brands before sending a machine.

```text
Use check-creator-shop-sales for @flurglassware in US TikTok Shop. Find the
account among the first five creator results for “coffee” sorted by 30-day GMV.
Verify the handle and use its TikTok Shop creator ID for both the performance
report and the first five promoted listings. Use the same rolling 30-day period.

Show reported GMV in USD, sales count, video and live GMV, and the top three
products by creator-attributed GMV with their listing IDs. Calculate the leader’s
share of creator GMV. Should we offer an espresso machine affiliate deal?
Render one charcoal AIsa card with orange accents. Include the snapshot date and
actual AIsa cost in USD, or “unavailable”.
```

![FLUR Coffee recorded $42,665.37 in 30-day video GMV and $0 in livestream GMV. The iced coffee glass set led with $28,242 and 637 reported sales.](assets/flur-tiktok-shop-sales-2026-12-08.png)

Kalodata reported nine products sold for creator ID `7132130276444800043`. The leading listing IDs were `1729477507295449940` (Iced Coffee Glasses), `1731721086267134804` (Latte Lovers Set) and `1731389026601898836` (Latte XL Glasses). GMV measures merchandise value before settlement. The report leaves the creator’s payout and commission unknown.

## Related AIsa pages

- [Review creator commerce data](https://aisa.one/docs/tasks/creators-get_commerce_stats)
- [Check a creator’s audience](https://aisa.one/docs/tasks/creators-get_audience)
- [Understand AIsa pricing](https://aisa.one/docs/guides/pricing)
