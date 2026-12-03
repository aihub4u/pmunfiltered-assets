# PM Unfiltered: daily content playbook

Account: Instagram @pmunfiltered.in (faceless, Hinglish-heavy, Indian IT/GCC delivery audience).
Brand: navy #0F1B2D, amber #FFB020, green #22C55E, coral #FF5A4E. "PM." wordmark with the amber dot.

## Daily slots (IST), every day
| Slot | Type |
|---|---|
| 07:00 | Image post (carousel, 6 to 8 slides) |
| 08:00 | Reel |
| 15:30 | Image post (carousel) |
| 17:00 | Reel |

## Buffer
- Organization "My organization" id `6b0bef9d785fb922224f3274`; Instagram channel pmunfiltered.in id `6b0bf5848541f09ecbe22a69`.
- Free plan: max 10 scheduled posts at a time. So the run builds the day **after tomorrow** (4 posts), which keeps 8 queued.
- Create posts with `schedulingType: automatic`, `mode: customScheduled`, `dueAt` like `2026-12-02T07:00:00+05:30`.
  Reels: `metadata.instagram = {type: "reel", shouldShareToFeed: true}`, video asset URL, thumbnailOffset ~2000.
  Carousels: `metadata.instagram = {type: "post", shouldShareToFeed: true}`, image assets with altText.
- The account owner chose auto-posting: schedule directly (no drafts). Never use shareNow unless asked.

## How to make a day
1. Read `content-log.md` (what has already been posted) and `topic-bank.md`. Pick 2 Reel topics + 2 carousel topics not yet used.
   Mix pillars across the day: one scenario/relatable Reel, one career/AI/framework Reel; one framework/template carousel, one career/email-script carousel.
2. Write `tools/days/YYYY-MM-DD.py` following `days/2026-12-02.py` (the worked example) and `kit.py` (r1..r5 are more examples).
   - Reels: 15 to 20 s, the hook visible in frame 1, a scene change every 1.5 to 3 s, visuals (chat bubbles, cards, stamps,
     checklists, timers, meters), amber highlight on the key words, CTA scene at the end. Build scene lengths in beats: `B = beat(track)`.
   - Use the 6 tracks in rotation (`kit.TRACKS`), don't use the same track twice in one day. The music credit is added to the caption automatically.
   - Carousels: cover slide = hook + sub line; one idea per slide; an example box on most slides; end slide = save/follow CTA.
   - Captions: Hinglish, hook line first, the takeaway, one question to drive comments, then the hashtag line last.
   - Never invent statistics. No real company or person names in examples. Keep it practical, no motivational filler.
3. `cd tools && python3 make_day.py days/YYYY-MM-DD.py` → renders to `assets/YYYY-MM-DD/` with `manifest.json`, and review sheets to `review/YYYY-MM-DD/`.
4. **Look at every review sheet** (Read the PNGs). Fix overflowing text, clipped words, empty frames, anything ugly; re-run.
5. Commit and push (`git -c push.negotiate=true push origin HEAD`). Check one URL per post returns 200 with curl.
6. Create the 4 Buffer posts from `manifest.json`. Then `list_posts` to confirm 4 new scheduled posts with `error: null`.
7. Append the 4 posts (date, slot, type, id, topic) to `content-log.md`, commit, push.

## Content rule: humour + a real-life example in EVERY post (from Raj, 29 Nov)
Every carousel, Reel and caption must have both:
1. **A funny hook or punchline**: relatable desi office/home humour (the "chhota sa change" client, the 58-minute "quick call", Sharma aunty knowing first, samosa as the diet blocker). Light and kind: laugh at situations, never at a group of people, and no real company or person names.
2. **A real-life example**: tie the PM concept to everyday Indian life (weddings, family trips, groceries, festivals, cricket, cooking, moving house, school projects) or a concrete office scene. Name the concept, show the everyday version, then the work version.
Pattern that works: everyday situation (funny) -> "that's literally <PM concept>" -> how to do it right at work (one practical takeaway).
- Carousels: slide 1 = funny hook with the everyday example; middle slides = concept with one real-life analogy each; last slide = practical takeaway + follow.
- Reels: hook line is the joke; one everyday scene per concept; punchline before the follow card. Prefer the illustrated collage scene pack (tools/stick/web/rl.js: stickers, polaroids, doodle draw-on) for real-life scenes.
- Captions: open with the joke, list the real-life <-> PM comparisons, end with a "tag the person who..." prompt.
Before scheduling, check each post: is there a laugh line? is there an everyday example? If either is missing, rewrite it.

## Voiceover and stick-figure Reels (Sarvam)
- Voiced Reels use the stick-figure style: write a spec like `tools/stick/specs/sample_scope.py` and build it with `python3 tools/make_stick.py <spec> <out.mp4>` (run `npm install` in tools/stick first). Scene types: message, reply (verdict galat/sahi), list, team, idea, timer, explain, checklist, cta. Each scene is timed to its voice line.
- **Script language: about 90% English, 10% Hindi** for flavour (e.g. "Weekend गया", "हो जाएगा ना?"). In `vo`, write Hindi words in Devanagari and English words in Latin script, since that is what Sarvam pronounces correctly. Write `cap` (the on-screen caption) fully in Roman script. One line per scene, 6 to 16 words, hook first. Speech-bubble and list text on screen should be mostly English too.
- Voice: **Sarvam stock voice "shubh" (bulbul:v3), pace 1.15, temperature 0.9**, chosen by Raj on 29 Nov. These are the defaults in voice.py, so set no env vars.
- In a day file, add voiced Reels as `{"slot": "08:00", "type": "stick-reel", "id": ..., "music": <TRACKS key>, "scenes": [...], "caption": ...}`. make_day.py builds them with make_stick.py and adds the music credit. When Sarvam is reachable, both daily Reels are stick-reels (7 to 9 scenes, 20 to 35 s). If Sarvam is unreachable, fall back to the silent motion `reel` type and say so in the report.
- The key lives in the private repo `aihub4u/pmunfiltered-private` (file `sarvam_key.txt`), cloned next to this repo at `/home/claude/pmunfiltered-private`. Never copy the key into this public repo, a commit, a caption or a report.
- Check first: `curl -s -o /dev/null -w "%{http_code}" -X POST https://api.sarvam.ai/voices/clone`. If it returns 000 (network blocked) or the private repo/key is missing, render the Reels without `"vo"` and mention it in the report.
- Write numbers as words in VO lines ("paanch minute"), keep English PM terms as they are (scope, sprint, UAT).

## Daily checks (same run)
- `list_posts` for status `sent` / `error` over the last 24 h. If a post errored, fix the cause (usually the media URL or format) and reschedule it into the next free slot.
- Sundays: `get_aggregated_post_metrics` for the last 7 days and per-post metrics; note the top 2 and bottom 2 posts in `content-log.md` under a "Weekly review" heading, and lean the next week's topics toward what worked.

## Report back
End with a short summary: posts created (slot, title), any failures fixed, and (Sundays) the week's numbers. Never claim a post was published unless Buffer shows `sent`.

## Monetisation status (29 Nov)
- Affiliate marketing is PARKED by Raj until the account grows. Do not add affiliate links, tool promotions or "comment TOOLS" prompts until he says otherwise.
- Focus now: audience growth with daily posts (humour + real-life rule). Any product launch or pricing needs Raj's approval first.

## VIRAL FORMAT (from 2 Dec, approved by Raj) - this overrides the older slot rules above
Data from the first 13 posts: Reels reached 110-645 people each, image posts only 3-4. Best post: the interview Reel (645 views, 13.5 s avg watch). Most Reels lost viewers after 6-10 s. Shares were 0-1.

**Daily mix (IST): 3 Reels + 1 image post**
| Slot | What | How it posts |
|---|---|---|
| 07:00 | Image post (carousel) with joke + real-life caption | automatic |
| 08:00 | Reel: **PM Interview Question No. N** series (numbered, daily, ends "Question No. N+1 tomorrow, follow") | automatic |
| 15:30 | Reel: **trending-sound Reel** (POV / corporate dictionary / desi family). Schedule it with `schedulingType: "notification"` so Raj gets a Buffer reminder, adds a trending sound in the Instagram app and publishes. Mix our music in anyway (he can swap it). | notification |
| 17:00 | Reel: POV / corporate dictionary / desi family (whichever was not used at 15:30) | automatic |

**Reel rules**
- 12-20 s for POV / dictionary / family Reels (4-6 voice lines); 20-25 s for interview Reels (6-7 lines). Never over 30 s.
- Hook text on screen from frame 0 (no slow intro). One joke per scene. Last scene loops back to the opening (e.g. clock back to "5 minute").
- End with a share trigger: "Tag the colleague who...", "Send this to your team group".
- Formats: (1) PM Interview Question No. N (track N in tools/content-log.md; next is No. 2 on 4 Dec), (2) POV: <situation>, (3) Corporate dictionary: "<phrase>" actually means..., (4) Desi family as PMs.
- Captions: hook line first, 3-5 short lines, PM tip in one line, share trigger, music credit, 8-10 hashtags. Do not write "#1"/"#2" (Instagram reads them as hashtags): write "No. 1".

**How to build a short Reel (the path used on 2 Dec)**
1. Write `tools/scripts/<id>.json`: a list of voice lines (Hindi words in Devanagari, English in Latin, ~90% English).
2. Write `tools/stick/specs/<id>.py` like `pov_quick_call.py` or `interview_1.py` (one scene per line, `cap` in Roman script, `vo_dir` = `review/<id>-vo`).
3. Voice: `python3 tools/voice_only.py tools/scripts/<id>.json review/<id>-vo` (needs the Sarvam key from the private repo).
4. Render: `cd tools && python3 make_stick.py stick/specs/<id>.py /tmp/<id>.mp4`, check 8 frames, fix overlaps.
5. Copy to `assets/<date>/<id>.mp4`, commit, push, check the raw URL returns 200, then create the Buffer post (customScheduled, IST offset, music credit in caption).
Scene types for short Reels (tools/stick/web/rl4.js): `pov` (lines, who, e1, e2), `callmin` (m0, m, tiles, muted, bubbles, keys, emojis), `tagend` (big, loopMin), `ivnum` (n, sub), `ivask` (q), `ivanswer` (ok, a, key, items[[emoji,label,word]]), `acfight`; plus everything in rl.js/rl2.js/rl3.js and the generic `cta` (emojis, l1, l2).

## Growth rules from the reference skills (2 Dec) - see tools/skills/README.md
These refine the VIRAL FORMAT section; where they conflict with older lines, these win.
1. **Design for SENDS, not likes.** A DM share counts several times more than a like for reaching non-followers. Every Reel's payoff should make the viewer think of one specific person. Use the send-prompt structures: named-persona favour ("send this to the colleague who..."), receipt for a running argument, tagged callout (POV), useful list with a memorable name, validation send.
2. **CTA: one ask, phrased as a send.** Use "Send this to the colleague who still believes in quick calls", not "Tag a friend / follow for more / comment YES" (those read as engagement bait and lose reach). Interview series may use "Question No. N+1 tomorrow" as the one ask.
3. **3-second cliff.** First frame shows a 3-5 word bold headline (sound-off viewers), the first spoken word is the most interesting word, no intro. Keep on-screen text out of the bottom fifth except our burned-in captions (y about 1345).
4. **One idea per Reel; open a loop in the hook, close it at the end; loop back to frame 0.** No dead air.
5. **Captions are the search surface.** First line = hook + keyword phrase people search ("PM interview question", "project manager", "client meeting"). Hashtags: 3-5 relevant ones only (not 10).
6. **Captions on screen are karaoke style** (spoken word pops in amber), already built into main.js.
7. **New format available: chat story** (`chat` scene, rl5.js): WhatsApp-style thread that drips in with typing dots. Params: title, msgs [{from: "them"|"me", text, key (caption word that triggers it), react}], stamp, stampCol. Great for client/manager/family messages; use it at least 2-3 times a week.
8. **Cuts snap to the music beat** automatically (make_stick.py, `beat_snap`, default on).
9. **Read Insights honestly on Sundays:** shares per reach, average watch time vs length, follows per Reel. High views with no follows means the topic was not clear.
10. **Trial Reels:** once the account passes 1,000 followers, test risky Reels as Trial Reels first (Raj does this in the app).

## Remotion motion kit (from 2 Dec, pilot: College to PM Ep1)
- Project: tools/remotion. Kit: src/kit/kit.tsx (Camera push/drift/shake/punch, Pop, SlideIn, Kinetic type, Typewriter, Draw-on paths, Stamp, Sticker, Card, Pill, Confetti, Ring, SpeedLines, Sfx), figure.tsx (posable SVG stick figure + accessories), frame.tsx (whip/zoom/slideUp/circle/glitch transitions, flash cuts, karaoke captions, series progress bar, brand bug).
- SFX are synthesised by make_sfx.py (no downloads). Music from tools/music.
- Build: voice lines via cloud task -> `python3 build_timing.py <id> ../scripts/<id>.json ../../review/<id>-vo captions/<id>.json` -> `CONC=2 node render.mjs <CompId> out.mp4` -> ffmpeg loudnorm I=-14.
- Stills for layout QA: `node render.mjs <CompId> --stills 10,50,90 /tmp/st`.
- Rules: something moves every frame, a new visual beat every 1-2 s, SFX on every cut/pop, hook readable from frame 0, captions in Roman script at y 1395.

## Lead magnet + follow gate (from 2 Dec)
- Promise everywhere: "College to PM: one step a day, with jokes."
- Free guide: guides/college-to-pm-playbook.pdf (public link: https://github.com/aihub4u/pmunfiltered-assets/blob/main/guides/college-to-pm-playbook.pdf). Rebuild with guides/build_pdf.py.
- Comment keyword: PM. Delivery is done by ManyChat (set up by Raj), followers only.
- EVERY Reel caption (not only the series) ends with: "Comment PM and I'll DM you the free College to PM Playbook (followers only)."
- EVERY Reel ends on a save-worthy card (checklist, template, comparison) before the CTA. Table of cards for the series is in the College to PM doc.

## Comment-to-DM status (2 Dec, 19:40 IST)
- DM link changed 3 Dec to https://pmu-dm-bot.nikkuraj786.workers.dev/playbook (opens the PDF directly; sending the file itself = InstantDM paid "PDF" option).
- LIVE via InstantDM (free plan; 7-day Pro trial until ~9 Dec, then Free = 500 DMs/month). Global automation on ALL posts, keywords "PM" and "playbook", 4 rotating public replies, follow gate ON ("Followers-only playbook" message + "Started following you" button), DM = playbook link + "Step 2 tomorrow".
- CHECK ON 9 DEC: does the follow gate still work after the trial ends (pricing page lists it as paid)? If not, the DM still goes out without the gate.
- Own bot (tools/dm-bot) deployed on Cloudflare (pmu-dm-bot.nikkuraj786.workers.dev, KV pmu-bot, VERIFY_TOKEN set, cron REMOVED). Meta app "PM Unfiltered Bot" id 1466573221584610 created (unified login). Blocked on Meta App Review + business verification for Advanced Access. Bot code must be adapted to graph.facebook.com (Facebook-login API) before use. Re-add cron only after approval.

## 15:30 slot = College to PM series (from 3 Dec)
- 15:30 is now the daily College to PM episode (Remotion, voiced, save card, automatic publishing). It is built in Raj's main session, not by the nightly job. If 15:30 is already filled in Buffer, the nightly job must leave it alone.
- NEVER use the "manager-hi" Reel/script (rejected by Raj on 2 Dec).
