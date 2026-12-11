# Hourly pulse: instructions for the hourly run

Runs every hour. It refreshes the **Latest post** numbers on the Daily scan tab and builds the "Hour by hour today" charts.

Uses Metricool only, which is free. The full competitor and trends scan stays once a day (see `daily-scan.md`), because running the Apify scrapers every hour would cost about 24 times as much.

## Rules
- **Read only everywhere** except the dashboard database's `pulse` collection.
- Never create, change or schedule anything in Metricool.
- Don't commit to any repo.
- Stay quiet: end with one short line, and don't write a report.

## Steps
1. **Load the tools.** Use ToolSearch to load ArtifactData and the Metricool tools.
2. **Pull the numbers.** Call Metricool `getAnalyticsDataByMetrics` with brandId `3893266`, covering the last 7 days in ET:
   - **Instagram feed posts:**
     `["IGPO02","IGPO03","IGPO06","IGPO07","IGPO28","IGPO14","IGPO13","IGPO08","IGPO27","IGPO15","IGPO29"]`
   - **Instagram reels:** call `getAnalyticsAvailableMetrics` (network `instagram`, connector `reels`). Then request the fields for date-time, content, url, views, reach, likes, comments, shares, saves and follows.
   - **Facebook posts:**
     `["FBPO02","FBPO03","FBPO06","FBPO11","FBPO12","FBPO13","FBPO08","FBPO14","FBPO23"]`
3. **Pick the post.** Choose the newest Instagram item (feed post or reel). If there's none in 7 days, widen the window to 30 days. Match its Facebook cross-post by caption and date.
4. **Add a point** to the `pulse` document for today's date in ET (id `YYYY-MM-DD`).
   - Use ArtifactData `get`. If the document exists, `update` it with `if_version`, setting `pts` to the old array plus the new point. Otherwise, `set` `{d, pts:[point]}`.
   - The point looks like this:
     `{at: epoch ms now, url, d: post date, t: first caption line, ty: "Carousel"|"Photo"|"Reel", ig:{views, reach, likes, comments, shares, saves, follows}, fb:{views, reach, reactions, comments, shares, clicks} or null}`
   - Keep at most 24 points. Drop the oldest.
5. **If Metricool fails,** write nothing and end with the line "Metricool unavailable."
