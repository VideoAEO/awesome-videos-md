# Vesper Arc video style

Thousands of thin glowing arcs on black show how things link up. It starts with one gold arc between two quotes, fills up into a dome of light, closes into a ring, splits into two kinds, and dives to the one point that explains it all. Big numbers are in gold Roman capitals, real words in a soft italic. No hard cuts. Voice led.

## At a glance

| | |
|---|---|
| **Good for** | Explainers and research videos about how things connect: customer questions, citations, orders, referrals or emails. YouTube videos from 3 to 10 minutes. |
| **Not good for** | App demos, fast promos and topics with no links to show. |
| **Best audience** | Curious viewers and business buyers who stay for a good mystery. |
| **Pros** | Looks expensive but is drawn in code, so there are no image credits to buy and new data is easy to swap in. |
| **Cons** | Needs real link data with a pattern in it, and a calm voice to lead it. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/vesper-arc
```

Then open and look at every image in `styles/vesper-arc/examples/keyframes/` and pull a few frames from `styles/vesper-arc/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/vesper-arc/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If the video is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the voice says, from my content and my data, and beside each line write what is on screen and what the arcs do. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the voice, the arcs and words timed to it, and quiet music only if I want it, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Arcs, words and page | WebGL and HTML canvas filmed in Chrome, starting from `kit/scene.js` | Required, free |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts Cinzel and Cormorant Garamond | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | A list of links (CSV or spreadsheet, a few thousand rows is best and a few hundred still works): each row joins one item to another, and every item has a place in an order, such as a date or page number. Where the data comes from. Two or three links that make a good story | A logo, one document line to show on the lit page |

**General vibe:** if I have no data yet, use clearly labelled made-up data and write "Made-up numbers" on screen.

## Reference images

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (54 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `kit/` | The code for the whole film | Start from this code. Change the data, words and times; keep the light, type and easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my data and words, not Thrandle or its delivery questions.

## Look

- **Frame.** 16:9 at 30 frames a second. For 9:16, use the ring and stack the words above it.
- **Light.** No thick lines. Every arc is one pixel wide and they are added on top of each other, so light builds up where many meet.
- **Stage.** Near black, a few faint stars, nothing else.
- **Gold means words, or the one arc to follow.** The other colours show where on the line an arc sits.

- **Night** `#06080D`: the background, always.
- **Gold** `#F3D48A`: big numbers, titles, the arc to follow.
- **Old gold** `#C08F3C`: bottom of the gold letters.
- **Cream** `#F2EDE2`: quotes and labels.
- **Amber** `#FFB248`: arcs at the start of the line.
- **Magenta** `#F054B8`: arcs before the middle.
- **Violet** `#8E68FF`: arcs after the middle.
- **Sky** `#46A6FF`: arcs near the end.
- **Sea green** `#4AE8A4`: arcs at the very end.
- **Paper** `#CDBE97`: the one lit page.

### On-screen type (set in code)

- **Big number:** Cinzel Black, 104 px. Gold from light to dark, with a soft glow. One on screen at a time, or two when comparing.
- **Title:** Cinzel ExtraBold, 76 to 112 px. Gold, letters set wide.
- **Small label:** Cinzel Bold, 21 to 25 px. Capitals with a lot of space between letters, under the number.
- **Quotes:** Cormorant Garamond Italic, 58 px. Cream. The key word turns gold.
- **Notes:** Cormorant Garamond Italic, 34 to 42 px. One short line under a label.
- **Chapter mark:** Cinzel Bold, 34 px. Top left, beside a thin gold bar.

## Shot types

1. **One thread.** A few gold arcs, a line and two quotes. Nothing else.
2. **The whole map.** Every link at once, with bars hanging below for how busy each day was.
3. **Two kinds.** The arcs split into two colours and pull apart, one number for each.
4. **The ring.** The line closes into a circle and the camera flies round it. The title sits on both sides, not on the light.
5. **One point.** Everything dims but the arcs from one place. A thin line drops to its number, on clear black.
6. **The page.** The only bright object: a lit sheet of paper with one marked line.

## Motion and pacing

The arcs never jump. Scenes fade, dim or turn into each other. No hard cuts. The camera starts slowly, stops slowly and drifts a little in between.

- **One link, drawn slowly.** Words: The quote appears one word at a time out of a soft blur, about as fast as a voice says it. Draw: One gold arc draws in 1.2 s with a bright spark at its tip. It starts slowly, speeds up and slows to land. Light up: The words both quotes share turn gold as the arc lands. Repeat: Keep hopping along the year, a little faster each time.
- **The map fills up.** Sweep: Bars and arcs appear from left to right. Allow about 5 s. Date: Add a thin line of light with the date, so viewers can see time pass. Count: The number climbs with the arcs, slows and stops. It then holds for at least a second. Glow: Where many arcs meet, the light builds up by itself. That is the pattern to talk about.
- **Pull two kinds apart.** Recolour: The rainbow melts into two colours in about 0.6 s: gold and blue. Part: Flip the blue arcs under the line, like a reflection. Count: One number for each side. They add up to the total from before. Rejoin: Fold back into one dome and bring the colours back.
- **The line closes into a ring.** Turn: The camera swings round and up. Take 3 to 4 s. Bend: Then bend the line until both ends meet, so the arcs become a glass-like dome. Dim: The light drops to about half before the title appears. Title: The gold letters start far apart and close up in just under a second. In the example it takes 1.3 s, with one word on each side of the ring.
- **Follow one point.** Flash: The whole dome lights up for about half a second. Dim: Fade everything else down in 0.4 s and leave only the arcs from one place. Dive: The camera moves in and to the side in 0.5 to 0.9 s. Name it: Drop a thin gold line from the point to one number, on clear black below the bars.
- **The lit page.** Arrive: The arcs go out, then a warm sheet of paper lights up. The camera moves in on one line. Mark: Yellow marker runs behind the line. It takes 0.8 s. Lift: Move the line where your story needs it. In the example it goes to the top of the page in 1.2 s. Back: Return to the arcs to show what changed: most of them fall away.
- **Pacing:** hold the full dome for at least a second after the number stops. When the voice makes an argument, keep the dome behind the words at about a quarter of its brightness.

## Sound

- **Voice:** leads everything. Land each arc and number as it is said.
- **Quiet:** leave about a second of near silence before most new chapters.
- **Music (optional):** one low swell under the title and one under the biggest number. Otherwise 18 dB or more quieter than the voice.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Read my data first and find the pattern: the busiest point, the longest link, the odd one out. Open on one link people understand, then show them all. Two columns: what the voice says, and what the arcs do. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types.
3. **Cost check.** The pictures spend no credits. Tell me the cost of the voice, if I use one.
4. **Stills.** One finished still per shot, made with the kit and my real data.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Record or make it. Get the time of every spoken word.
7. **Data.** The example's data and words are written into the code, so replace all of these:
   - `makeData()` in `kit/arcs.js` must return `D` (four numbers per link: start 0 to 1, end 0 to 1, a random number 0 to 1, and 1 for links from the point to follow, otherwise 0), `day` (how busy each step of the line is, about 0 to 4, for the bars) and `hub` (where the point to follow sits, 0 to 1).
   - `NARC` in `kit/scene.js` is the number of links. Totals on screen are counted from the data.
   - The second kind in the split is every link whose random number is 0.79 or more. Set that number from my own category instead.
   - In `kit/scene.js`: the point to follow (`121.4`, and `121` in `bars`), the number left at the end (`64`), the first arcs (`HOPS`), the 365 steps and month names (`DAYS`, `ML`, `MON`, `dayStr`) if the line is not a year, and every phrase on screen.
8. **Retime.** Every camera move and brightness is a list of [seconds, value] in `K` at the top of `kit/scene.js`. Move them to match the voice.
9. **Render** with `kit/cap.py`, join with ffmpeg and add the voice.
10. **Check** a frame every half second: no words over bright arcs, no clipped labels, numbers match the data.
11. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do start with one link people understand, then show them all.
- Do say what the line along the bottom means before the arcs arrive.
- Do keep gold for words and for the one arc to follow.
- Do dim the arcs before you put words on top.
- Do come back to the dome after every detour.
- Do say where the data comes from, small, bottom left.
- Don't draw thick lines. The glow comes from many thin ones.
- Don't show the full dome in the first few seconds.
- Don't use hard cuts.
- Don't put more than one big number on screen, unless you are comparing two.
- Don't leave the arcs at full brightness behind a sentence.
- Don't use made-up numbers in a real video.
- Don't copy the example's words, numbers or name. Copy the look.

## Style values

```yaml
style: Vesper Arc
format: 16:9, 1920 x 1080, 30 fps
colour:
  background: "#06080D"      # a touch lighter in the middle, "#0B0E15"
  gold: ["#FFF3D0", "#F3D48A", "#C08F3C"]   # top to bottom of the letters
  cream: "#F2EDE2"
  arcs: ["#FFB248", "#FF765C", "#F054B8", "#8E68FF", "#46A6FF", "#4AE8A4"]   # left to right
  two-kinds: ["#FFBD5C", "#5C9EFF"]
  paper: "#CDBE97", marker "#F0CE62"
arcs:
  count: 20,000 to 45,000
  line: 1 px, added on top of each other so light builds up
  height: 0.72 x half the distance it spans   # 1.15 for the first gold arcs
  glow: two soft blurs, one tight and one wide
  brightness: { full: 1, behind-words: 0.25 to 0.5 }
gold-arc: 4.6 px, with a bright tip and a small diamond at each end
bars: one per day under the line, same colours, 62% strength
type:                         # all free, Google Fonts
  numbers-and-titles: Cinzel 800 to 900
  labels: Cinzel 700, wide letter spacing
  quotes-and-notes: Cormorant Garamond Italic 500
motion:
  camera: slow start, slow stop, a slow drift in between
  gold-arc: 1.2s
  words-in: 0.3s each, out of a 9 px blur
  fill: 5s, left to right
  into-a-ring: 3.5s
  title-letters-close: 1.3s
  recolour: 0.6s
  flip-under-the-line: 1.4s
  dive-to-a-point: 0.5 to 0.9s
  number-in: 0.4s
  hard-cuts: none
sound: voice led, near silence between chapters, one swell for the title
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/vesper-arc/) again and compare: every move in your video matches its clip there.
- Every number said matches the screen and the data, and the source is on screen.
- There are no hard cuts.
- Words never sit on arcs at full brightness.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
