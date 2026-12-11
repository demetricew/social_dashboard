# Daily growth scan: instructions for the scheduled run

Runs every morning at 6:05 AM ET. It fills the **Daily scan** tab of the Content OS dashboard.

- Dashboard artifact: https://claude.ai/artifact/CxfyZLLmQQCFotjW169zw8
- Database collection: `scans`. Each document's id is the scan date in ET (`YYYY-MM-DD`).
- Account: @demetricemwilliams (Instagram).

## Rules
- **Read only, except the dashboard database.** Metricool is read only too.
  - Do not create, change or schedule anything in Metricool or on Instagram.
  - Do not edit the `posts`, `recs` or `trends` collections.
- **Use NIV** for any Bible quote.
- **Write plainly:** short sentences, no jargon, and numbers with commas.
- **Don't send personal details** (name, email) to any outside service.
- **Keep the cost low.** Use exactly the scraper calls below, once each. Never turn on transcripts, downloads or share counts.
- **Don't commit to any repo.** Keep working files in the scratchpad.

## Accounts
- Me: `demetricemwilliams`
- Competitors:
  - `litwithprayer`
  - `pastorkeion`
  - `mannyarango`
  - `omareltakrori`
  - `mikemalagies`
  - `marissafarrow`
  - `myrongolden`
  - `dhariusdaniels`
  - `pastorypj`

## Steps

### 1. Read the last scan
Load the ArtifactData tool with ToolSearch first. Use ArtifactData `query` on `scans`, with `order_by` `d` desc and `limit` 1. You need it for the day-over-day changes.

### 2. Reels
Use the Apify Instagram reel scraper tool (`mcp__Apify_Instagram__apify--instagram-reel-scraper`). Make two runs:
- **My account:**
  - username `["demetricemwilliams"]`
  - resultsLimit 5
  - skipPinnedPosts true
- **Competitors:**
  - the 9 competitor usernames above
  - resultsLimit 5
  - skipPinnedPosts true
  - onlyPostsNewerThan "2 days"

Then fetch the dataset items with these fields:

`ownerUsername,shortCode,timestamp,videoPlayCount,likesCount,commentsCount,videoDuration,caption,musicInfo.song_name,musicInfo.artist_name,musicInfo.uses_original_audio`

Ignore items whose `ownerUsername` isn't one of the 10 accounts. Those are co-authored posts.

### 3. Followers
Run the Apify Instagram profile scraper (`GET /?username=…`) once per account, 10 calls in total. The output is large and gets saved to a file. Read only `followersCount` and `postsCount` from the JSON `body`, using python.

### 3b. Latest post (Metricool, read only)
Load the Metricool tools with ToolSearch. Call `getAnalyticsDataByMetrics` with brandId `3893266`, covering the last 7 days (ET):
- **Instagram feed posts:**
  `["IGPO02","IGPO03","IGPO06","IGPO07","IGPO28","IGPO14","IGPO13","IGPO08","IGPO27","IGPO15","IGPO29"]`
  These are date-time, text, url, type, views, reach, likes, comments, shares, saves and follows.
- **Instagram reels:** call `getAnalyticsAvailableMetrics` (network `instagram`, connector `reels`) once. Then request the reel fields for date-time, content, url, views, reach, likes, comments, shares, saves and follows.
- **Facebook posts:**
  `["FBPO02","FBPO03","FBPO06","FBPO11","FBPO12","FBPO13","FBPO08","FBPO14","FBPO23"]`
  These are date-time, text, link, views (impressions), reach, reactions, comments, shares and clicks.

Pick the newest Instagram item, feed post or reel. If there's none in 7 days, widen the window to 30 days. Match the Facebook cross-post by the same caption and date.

If Metricool fails or isn't connected, leave `latest` out and say so in the brief.

### 4. Trends
Run 3 WebSearch calls in standard mode:
- trending Instagram Reels audio this week
- trending Christian / faith / prayer / Bible content on Instagram and TikTok this week
- trending gospel / worship songs on Reels and TikTok this week

Prefer pages dated within the last 10 days. Say when a ranking is older.

### 5. Build the scan document
Fields:

- `at`: epoch ms now.
- `d`: today's date (ET).
- `sum`: one or two sentences. How my account did since the last scan, plus the single biggest pattern across competitors.
- `moves`: 3–4 specific things to do today.
  - Each move should point to evidence from today's data.
  - He records only 6 times a year. So favor moves that use what already exists: clips from the Faith Lab episodes, carousels, Stories, captions, replies. Also include short prayer reels, which are quick to film.
  - Don't repeat yesterday's moves word for word.
- `me`:
  - `f`: followers.
  - `fd`: followers minus the last scan's `me.f`, or null on the first scan.
  - `posts`: posts on the profile.
  - `note`: optional. Anything unusual, such as a new post or a spike.
  - `reels`: newest first. Each reel is `{sc, d, cap, v, c, dur, dv}`:
    - `sc`: shortCode.
    - `d`: date.
    - `cap`: the first line of the caption.
    - `v`: views.
    - `c`: comments.
    - `dur`: seconds.
    - `dv`: views minus the same reel's `v` in the last scan, or omit it if the reel is new.
- `latest`: the newest post, from step 3b. Fields:
  - `d`: date.
  - `t`: the first line of the caption.
  - `ty`: "Carousel", "Photo" or "Reel".
  - `url`.
  - `ig`: `{views, reach, likes, comments, shares, saves, follows}`.
  - `fb`: `{views, reach, reactions, comments, shares, clicks, url}`, or null.
  - `note`: 1–2 sentences. What changed since yesterday and what it means.
- `comps`: one entry per competitor, `{h, f, fd, new48, med, best}`:
  - `h`: handle without @.
  - `f`: followers.
  - `fd`: followers minus the last scan's value.
  - `new48`: reels posted in the last 48 hours.
  - `med`: median views of those new reels. If there are none, keep the last scan's `med`.
  - `best`: the new reel with the most views, as `{sc, d, cap, v, c, dur}`, or null.
- `wins`: 3–5 standout faith reels from today's competitor data. Pick by views compared with that creator's usual `med`, not raw views. Each is `{h, fmt, sc, cap, v, c, dur, why, you}`:
  - `fmt`: a 2–3 word format name.
  - `why`: what made it work, with numbers.
  - `you`: how Demetrice could use it.
  - Skip business-only content from @omareltakrori and @myrongolden unless the format is the lesson.
- `topics`: up to 6 entries, `{t, why, src?}`. Themes showing up in competitor captions and on the web.
- `sounds`: up to 6 entries, `{t, a, why, src?}`.
  - Note when the winners use original audio.
  - Note any song used under a winning faith reel (from `musicInfo`).
- `sources`: `[{n, u}]` for the scrapers and every web page used.

### 6. Write
Use one ArtifactData `batch` on the dashboard URL:
- `set` `scans/<date>`. Write it to a local JSON file and pass it as `file_path`.
- `update` `comps/<id>` with the new `f` and `src: "Daily scan (Apify), <Mon D YYYY>"`.
  - Read `comps` first to get each document's version and pass it as `if_version`.
  - Doc ids:
    - demetricemwilliams → `me`
    - pastorkeion → `keion`
    - dhariusdaniels → `dharius`
    - marissafarrow → `marissa`
    - omareltakrori → `omar`
    - all others → the handle itself (`litwithprayer`, `mikemalagies`, `myrongolden`, `mannyarango`, `pastorypj`)

### 7. Report (this becomes the morning email)
End the run with a short morning brief in plain text, under 200 words. The run's summary is emailed and pushed to Demetrice's phone, so make it readable on its own:

- **Followers:** the count and the change since yesterday, plus how your newest reel did.
- **Latest post:** Instagram views, reach, likes, comments, shares and saves, plus Facebook views and reach, with the change since yesterday.
- **Do this today:** the moves, numbered.
- **Working for others:** the top 2 wins. Give the handle, the views and the reason in one line each.
- **Trending:** 2 topics and 2 sounds.
- **Dashboard:** end with the link https://claude.ai/artifact/CxfyZLLmQQCFotjW169zw8 (Daily scan tab).

If a scraper fails, still write the scan with what you have, and say in `sum` and in the brief what's missing.
