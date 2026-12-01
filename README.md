# Content OS

A personal social media command center for @demetricemwilliams, built as a Claude artifact.

Live page: https://claude.ai/artifact/CxfyZLLmQQCFotjW169zw8

## What's in it

- **Overview**: Instagram views, engagement, follower change, best day to post, posting consistency and top content, with live data from Metricool. A growth coach (Claude) picks the next three posts.
- **Content calendar**: Calendar, Pipeline and List views covering planner posts, Metricool drafts and published posts. Stages: Idea → Scripting → Filming → Editing → Scheduled → Posted.
- **Script studio**: Brief → Hook → Script → Caption → Shots → Thumbnail, with Claude for hooks, captions, hashtags (5 max), music ideas and verse checks, plus a thumbnail maker that exports PNGs.
- **Sort my saves**: drop in screenshots and Claude files each one into Use this week / Idea bank / Let go. Your content week at a glance builds itself.
- **Trends**: web research Claude writes into the dashboard; ask Claude in chat to "refresh my trends".
- **Format library** and **Competitors**.

## Publishing rule

The dashboard never publishes to social media. "Send to Metricool" only creates a **draft** (`draft: true`, `autoPublish: false`), and you publish it yourself from Metricool.

## How it runs

`index.html` is a single self-contained page served as a Claude artifact. It uses these artifact capabilities:

| Capability | Used for |
|---|---|
| `db` | Posts, saves, trends, competitors, settings |
| `mcp` → Metricool | Analytics, scheduled posts, best time, create **draft** |
| `sample` (images) | Claude writing + screenshot sorting |
| `downloads` | Thumbnail PNG export |

Opened outside claude.ai, the page shows a Metricool snapshot from Dec 1, 2026 and doesn't save changes.

## Updating

Edit `index.html`, then ask Claude to republish it to the artifact (slug `60da73ae-d48a-4982-a007-4025ff6f7917`).
