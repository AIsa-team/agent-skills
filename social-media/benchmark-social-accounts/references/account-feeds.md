# Account feeds by platform

Use the operation reference as a discovery target. Inspect the current MCP or CLI schema before building arguments, particularly sort values, field types, cursors and prices. One public author feed is usually enough to begin. If a post list lacks the metric the user needs, look for a documented per-post read and quote the extra calls before enriching a bounded sample.

| Platform | Account and authored content | Sampling detail |
| --- | --- | --- |
| X | [Get User Tweets](https://aisa.one/docs/api-reference/twitter/get_twitter-user-last-tweets) accepts `userName` or `userId`. [Get User Info](https://aisa.one/docs/api-reference/twitter/get_twitter-user-info) resolves a handle or supplies a profile snapshot when needed. | Use the live schema's types for `count` and `includeReplies`. Follow `next_cursor` when `has_next_page` is true. Separate original posts, quotes, replies, and reposts. Compare likes, replies and reposts as distinct measures. |
| Instagram | [Profile media](https://aisa.one/docs/api-reference/instagram/instagram-profiles-profile-media) accepts public handles, profile URLs or IDs. Alternatively, [Business Discovery](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_accounts_accountid_2b1a7f) accepts a peer Business/Creator username, a recent-media limit, and the caller's [connected Instagram account](https://aisa.one/docs/api-reference/aisa-social/get_aisa_social_apis_v1_social_accounts) linked via Facebook Login. | Use the posts or Reels tab for authored media. Page direct reads with the returned cursor. Business Discovery gives a recent slice. Count carousels once, cite the permalink, and keep hidden likes null. |
| TikTok | [Profile videos](https://aisa.one/docs/api-reference/tiktok/tiktok-profiles-handle-videos) accepts a handle. | Use latest ordering for a recent window. Inspect pinned videos' original dates. Keep plays, likes, comments and shares separate where returned. |
| YouTube | [Channel videos](https://aisa.one/docs/api-reference/youtube/youtube-channels-videos) and [channel Shorts](https://aisa.one/docs/api-reference/youtube/youtube-channels-shorts) accept a handle or channel ID. | Long-form uploads and Shorts have separate feeds and cursors. Use latest ordering for recency. For an all-format brief, sample both and state coverage. Compare views for posts of similar age within each format. |
| LinkedIn | [Company posts](https://aisa.one/docs/api-reference/linkedin/linkedin-companies-posts) accepts a company page URL or slug. For a person, [resolve the handle](https://aisa.one/docs/api-reference/linkedin/linkedin-people-resolve) and use the returned entity ID for [person posts](https://aisa.one/docs/api-reference/linkedin/linkedin-people-entityId-posts). | Company results use the returned next page, while person results can expose a cursor. Separate organization and individual cohorts and identify reshares. |
| Facebook | [Profile or Page posts](https://aisa.one/docs/api-reference/facebook/facebook-profiles-posts) accepts a public URL or Page ID. | Use the account's own feed and returned cursor. Keep reactions distinct from comments and shares. Exclude visitor or shared posts from the authored cohort. |
| Threads | [Profile posts](https://aisa.one/docs/api-reference/threads/threads-profiles-handle-posts) accepts a public handle. | Inspect the returned slice and timestamps. The documented input has no cursor. Report the dates the slice covers. |
| Pinterest | [Public boards](https://aisa.one/docs/api-reference/pinterest/pinterest-profiles-handle-boards) by handle, then [board pins](https://aisa.one/docs/api-reference/pinterest/pinterest-boards-pins) by returned board URL. | This samples curation. Credit original Pins to the peer only with creator attribution. Specify boards covered and deduplicate Pins that appear on several boards. |

## Other public author feeds

These discovery targets are available in the TikHub provider catalog. Select the exact operation returned for the requested network and quote the read. Keep counts and units native to the platform. A valid account link or the appropriate identity lookup must establish any required ID. [AIsa social platform catalog](https://aisa.one/products/social)

| Platform and content | Discovery target | Account input and caveat |
| --- | --- | --- |
| Reddit submissions | `get_tikhub_reddit_app_fetch_user_posts` | Supply `username`, choose newest submissions and follow `after`. A user's submissions differ from their comments. Keep the returned score labeled as a score. |
| Bilibili uploads | `get_tikhub_bilibili_web_fetch_user_post_videos_v2` | Use the uploader's `uid`, a bounded `ps` and successive `pn` pages. |
| Douyin videos | `get_tikhub_douyin_app_v3_fetch_user_post_videos` | Resolve `sec_user_id`, bound `count` and carry `max_cursor` from the response. |
| Xiaohongshu notes | `get_tikhub_xiaohongshu_app_v2_get_user_posted_notes` | Use `user_id` or the documented share input. Inspect the upstream data for errors even after a successful transport response. |
| Weibo originals | `get_tikhub_weibo_web_v2_fetch_user_original_posts` | Use the user's `uid`. For paging follow the operation's documented `since_id` prerequisite. |
| Zhihu answers | `get_tikhub_zhihu_web_fetch_user_answers` | Use `user_url_token`, creation-time ordering and offset. Label the cohort as answers. |
| Kuaishou videos | `get_tikhub_kuaishou_app_fetch_user_post_v2` | Resolve the numeric `user_id` and pass the returned `pcursor`. |
| WeChat Official Account articles | `post_tikhub_wechat_mp_v2_fetch_account_articles` | This is a read operation. Use the account's `gh_username` in the documented body and carry the returned offset. |
| Xigua posts | `get_tikhub_xigua_app_v2_fetch_user_post_list` | Use `user_id` and the feed's continuation value in `max_behot_time`. |
| Pipixia posts | `get_tikhub_pipixia_app_fetch_user_post_list` | Use `user_id` and follow the cursor and page-count rules in the live schema. |

For another network, verify the account-to-post path before reporting results. If only evidence supplied by the user is available, identify it as a supplied sample and state its coverage.
