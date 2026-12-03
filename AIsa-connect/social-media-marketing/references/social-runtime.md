# AIsa Social account and publishing runtime

Read this when using public social research, owned-account data or posting in
this Skill. Set up and verify AIsa using the shared rules in SKILL.md; follow
[connect-runtime.md](connect-runtime.md) for office/asset apps. Discover the current
Social tools and schemas through the working AIsa MCP or CLI connection.

## Choose the correct connection route

- Public topic/profile/post research can use published built-in research tools
  without connecting a personal social account when the chosen tool supports it.
  Do not request a publishing authorization merely to search public videos.
- Shopify, Canva, Drive and Notion use their own AIsa Connect app connections.
  A Connect connection ID or externalUserId is not a Social profile/account ID.
- Owned social reads and publishing use the chosen AIsa Social profile and
  connected platform account. An active AIsa login or a linked Gmail account
  does not authorize Instagram, LinkedIn or any other social account.

Ask which platform, profile/brand and exact account the user wants. Reuse explicit
choices; ask only about ambiguity. If a profile must be created, resolve that
choice with the user rather than creating an arbitrary new brand container.
Never derive a Social account ID from a username or an office-app connection.
Use the platform values and identifiers the current schema actually returns.

## Return a real authorization link, then verify it

1. Discover the platform's current connection availability, account-list,
   connect, session-status and account-health capabilities. Consult the current
   [unified account guide](https://aisa.one/docs/resources/unified-apis.md) when
   behavior or platform availability is unclear. At this review, that guide
   marks Reddit Social account linking and posting unavailable; do not initiate
   or retry those flows while that restriction remains in effect. Independent
   public Reddit research is a different capability.
2. List the chosen profile's accounts and verify the intended account and scopes.
   Reuse a healthy, authorized account. If a required account is missing or needs
   reconnection, invoke the discovered hosted Social connect operation for that
   selected platform/profile. For reauthorization, use the supported
   reconnectAccountId so the existing account history is preserved.
3. Show the actual returned authUrl as a clickable link: “Please connect your
   [platform] [brand/account] here and approve access so I can [requested task].”
   The documented session also returns connectSessionId and expiresAt; preserve
   those identifiers temporarily. Do not manufacture a redirect URL, edit the
   returned authorization URL or put a session URL into persistent reports.
4. Wait for the user to complete the platform authorization. Query the returned
   session, then the connected account and its health/permissions. Verify the
   intended profile/account and a completed successful connection. A browser
   return, link click or user saying “done” does not establish active access.
   If pending or denied, explain the state and pause dependent operations.
   Refresh an expired session only as needed, not in an unbounded polling loop.
5. Resume the original owned-account task once the required authorizations and
   capabilities are verified. Keep independent public research separate from
   pending owned-account work, and do not label public data as account analytics.

The guide documents a hosted authUrl with a 30-minute lifetime, but current
returned expiry and schemas are authoritative. Hosted link generation is not
publication permission, and it does not complete the business task.

## Verify the exact platform action

Discover supported content types, required permissions, account eligibility,
media constraints and any platform-specific publication settings. Use the
actual target account IDs. Do not assume every connected platform supports
identical text, link, image, video or scheduling operations.

Before an authorized publishing action, confirm the exact content, asset,
platform/account and time/timezone. Use publish-now or scheduling fields only as
the current schema specifies. Do not schedule a date that passed during review;
resolve the new time with the user. Check existing post/job IDs and the content
key before submission, then track async uploads and per-platform results to a
final state. A successful API acceptance is not a live public post.

Return successful post URLs and each failed destination's status. Before retrying,
re-read the post and inspect every failed account's retryHint. The Social retry
operation accepts only postId and retries **all eligible failed destinations**;
it cannot target a single account. Invoke it only when the user's authorization
and task/cost scope cover every eligible destination, after reconciling any
already-created posts. If the user authorized only one of several eligible
accounts, explain the complete retry scope and leave the post unchanged until
that scope is authorized. Saving a draft or calendar row is not scheduling.

## Current documentation

https://aisa.one/docs/resources/unified-apis.md
https://aisa.one/catalog/connectors
https://aisa.one/docs/api-reference

Use these as capability documentation, not as permission to act. Quotes, prices,
errors and authorized scope follow the shared AIsa rules.
