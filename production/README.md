# Faith Lab production pack

Everything for the Jan 7 and Feb 4 episodes, in the gold and cream brand style. The graphics are 1920×1080 at 30 fps, so they drop into any editor (CapCut, Premiere, DaVinci Resolve, Final Cut).

**Start here:** `EDIT-GUIDE-jan7.md` and `EDIT-GUIDE-feb4.md` list every graphic with its script cue and estimated timestamp.

| Folder | What's inside |
|---|---|
| `banner/` | YouTube channel banner, 2560×1440 (upload `youtube-banner-2560x1440.jpg`). The SAFE-AREA-CHECK copy shows what phones, desktop and TV crop |
| `video/faith-lab-intro-1080p.mp4` | 8.5 s animated intro with music |
| `video/faith-lab-transition-ALPHA.mov` | 1 s gold wipe with a transparent background (ProRes 4444) and whoosh. Cut under it at 0.5 s. Also `.webm` (alpha) and `GREENSCREEN.mp4` for editors that need chroma key |
| `cards/jan7`, `cards/feb4` | Title card, a chapter card for each part, Three Steps (plus 3 builds), Prayer and Close, end screen |
| `lower-thirds/` | Transparent PNGs: name, crisis lines (988, DV hotline), chat prompts (STAY or GO, ME, FREE, DONE, CLARITY, LAB, one word, heart, what are you carrying), subscribe, next month |
| `lower-thirds/info-bars/` | Faith Lab info bars (ink-and-gold label with the same slant as the transition, cream paper body): Study Notes, Follow (QR to Instagram), Subscribe, Prayer, Next Month (Feb 4, Mar 4), Need Help 988 (QR), Not Safe DV hotline (QR). `_preview.png` shows them all |
| `lower-thirds/by-episode/<ep>/` | Stay Connected and Salvation bars for each episode, 2 versions each (version 1 = two-tier, version 2 = slanted). Jan 7 is emerald, Feb 4 is navy. QR goes to Instagram |
| `lower-thirds/forest/` | Forest set: Stay Connected and Salvation, 2 versions each, with an original forest-and-wildflowers scene behind the dark panels (`tools/forest.py` draws it) |
| `lower-thirds/newyear/` | New Year set: midnight blue with gold fireworks and confetti, with 2027 wording ("Start 2027 with Jesus", "Stay Connected in 2027"). Rebuild any set with `python3 tools/scene_bars.py forest|newyear <scratch dir>` |
| `scripture/<ep>/overlay/` | One transparent lower-third per Scripture reading (NIV), numbered in reading order |
| `scripture/<ep>/fullscreen/` | The same verses as full-screen cards, for longer readings |
| `music/` | Intro sting, a 64 s music bed that loops cleanly (for the prayer and outro; keep it far under your voice), transition whoosh. All original, synthesized for Faith Lab, so they're safe from copyright claims |
| `email/` | Email list plan, welcome emails, monthly template, and the free study-notes PDFs people get for commenting LAB |

Put this NIV notice in each episode's YouTube description:
"Scripture quotations taken from The Holy Bible, New International Version®, NIV®. Copyright © 1973, 1978, 1984, 2011 by Biblica, Inc.™ Used by permission. All rights reserved worldwide."
