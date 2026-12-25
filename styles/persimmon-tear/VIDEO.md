# Persimmon Tear video style

A presenter talks to camera, and strips of torn paper rip open beside them with the words that matter. A pen loops round the key ones in orange. Lists live on squared paper as a stack of torn strips, steps build on a green panel under the presenter, and rows of fat pill shapes wipe the screen between parts. Everything looks like ribbed card.

## At a glance

| | |
|---|---|
| **Good for** | Numbered lists, tips, trend round-ups and report summaries. YouTube videos from 5 to 15 minutes, with one speaker. |
| **Not good for** | Quiet brand films, long product demos and videos with no speaker. |
| **Best audience** | Marketers, founders and teams who want a report or a list to be fun to watch. |
| **Pros** | Lively and easy to follow: the strip board shows where you are, and each point gets a label you can read at a glance. |
| **Cons** | Needs a speaker on camera (your own footage or an AI avatar), and a new graphic every few seconds takes planning. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/persimmon-tear
```

Then open and look at every image in `styles/persimmon-tear/reference/` and pull a few frames from `styles/persimmon-tear/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/persimmon-tear/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write what gets drawn. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the drawings timed to it, and quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| The presenter | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone or webcam |
| Strips, rings, pills and pages | HTML and SVG filmed in Chrome, starting from `kit/pt.js` | Required, free |
| Voice | The voice in the presenter footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Music (optional) | `sounds/music.mp3`. Included, free to use | Already included |
| Assembly | ffmpeg, and the fonts Brygada 1918 and Figtree | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic, script or report, and presenter footage (1920x1080 or larger, or an AI avatar) | A logo, real figures for a chart, a page or report to show |

**General vibe:** use made-up examples. Never show made-up figures as if they were real ones about my product.

**How much face:** this is a presenter style, so when you ask how much of the video should show the face (stage 1), recommend about 70%, counting the steps panel and the small tablet, not 20%. If an AI presenter for that long costs too much, use more boards and pages and say what the video loses.

**Does not make:** product demo, promo, thought leadership, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up booking desk called "Hobnel". The presenter is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (28 s, 16:9, music, no voice) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for every move | Start from this code. Change the words and layouts; keep the torn edges, the texture and the timing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video. It packs every move into 28 seconds, so it is busier than a real video.

Copy the look, not the content: use my words and my numbers, not our seats and classes.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, put the presenter in the upper half and the strips below.
- **Presenter.** Exactly as filmed: no colour change, no dark corners. Punch in to make room for a label, and keep the whole face clear.
- **Strips.** Torn on the short sides, nearly straight on the long ones, tilted 1 or 2 degrees, with a soft shadow. Once landed they stay still.
- **Texture.** Fine vertical ribs on every coloured surface. A faint square grid on boards and heading strips.
- **Toys.** At most two small 3D objects in the corners, turning slowly. Optional.
- **Colours.** Persimmon `#F75A0B`: torn strips, pen rings, key numbers. Forest `#0B3A3A`: panels, headings, a speech bubble. Mint `#BFD9D0`: opened strips, labels, paper shapes. Cream `#F8F6F1`: boards and pages. Slip `#E7ECEF`: squared paper for headings. Plum `#4B0A3C`: corner shapes, one bar in a chart. Lilac `#D5CBE4`: title cards, a speech bubble, corner shapes. Coal `#1A1C1F`: a few dark tiles and pills.

### On-screen type (set in code)

- **Strip headings:** Brygada 1918 Bold, 55 to 65 px. Forest on squared paper, orange full stop.
- **Labels:** Brygada 1918 SemiBold, 35 to 45 px. White on orange.
- **Long lines:** Brygada 1918 Regular, 60 to 115 px. White on forest.
- **Big numbers:** Brygada 1918 Bold, about 90 px. Orange, often ringed.
- **Small text:** Figtree Regular / Medium, 28 to 34 px. Forest on paper, or pale mint on forest.

## Shot types

1. **Labels beside the presenter.** Two torn labels, each with a speech bubble, joined by a pen line.
2. **Steps under the presenter.** A forest panel with three columns. A band of half circles rolls along its top edge.
3. **Torn strip board.** Numbered orange strips on cream squared paper, with two small 3D toys in the corners.
4. **The line to remember.** A forest panel beside the presenter, with an orange scrap of paper behind the key word.
5. **Page with a tablet.** A guide page blurs back, one card stays sharp, and the presenter keeps talking in a tilted tablet.
6. **Question page.** One big question on forest green, with one word ringed.

## Motion and pacing

- **Torn labels and pen rings.** Label: A strip of paper rips open from the middle in about 0.5 s. Ring: An orange pen loops round it in about 0.5 s. Bubble: A speech bubble pops in under it in about 0.3 s. Line: The ring unwinds into a line that runs down to the next label.
- **A strip rips open into a title.** Strips: Numbered strips rip open one after another. Rip: One strip splits in about 0.5 s and shows its real name, with a white torn edge. Push: A lilac page pushes in from below in about 0.5 s and the strip grows onto it, next to a big ringed number. Hold: The title card stays for about 2 s.
- **Steps build under the presenter.** Panel: The panel slides in within about 0.4 s. Band: Half circles along the edge roll one tile about every second. Label: Each label turns from mint to orange in about 0.3 s. Words: The step types on, then its short note fades in.
- **Rows of pills wipe the screen.** Cover: Five rows slide in from both sides and fill the screen in about 0.45 s. Hold: The full pattern stays for a moment, about 0.25 s in the original and a touch longer in ours, to hide the cut. Leave: The rows slide off in about 0.5 s. Next: The new page is already there, and its words start to land.
- **The line worth remembering.** Panel: A forest strip opens beside the presenter in about 0.4 s. Words: Words land about 0.17 s apart, from grey to white. Scrap: An orange scrap of paper rips open behind the word that matters. Note: A small paper note lands on the corner of the panel.
- **One card lifts off a page.** Page: The page scrolls to the part that matters. Blur: Everything else blurs in about 0.4 s while one card stays sharp. Highlight: A soft orange highlight wipes over the words in about 0.4 s. Ring: The pen rings the number.
- **Cuts:** something changes every 3 to 5 seconds, often just a closer view of the presenter.
- **Parts:** open each part on the strip board, rip open its strip, then the title card.

## Sound

- **Voice:** leads everything. Rip a strip open as its words are said.
- **Music (optional):** very quiet under the talk, up on the end card. `sounds/music.mp3` runs at about 99 beats a minute.
- **Sound effects (optional):** a soft paper sound on the biggest rips only. None in our example.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the presenter says, and what is on screen (the strip, ring, step or page). Give each part a number and a short name for the strip board. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part a board, a title card and a mix of the six shot types.
3. **Cost check.** The graphics spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit, with a frame of the presenter in place.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Presenter and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Draw.** Build each move from the closest page in `kit/`. Start each strip on the word it names.
8. **Render** each page with `cap.py`, then join them with ffmpeg and add the voice.
9. **Check** a frame every half second: nothing over the face, no clipped words, no drifting labels.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do rip a strip open as you say its words.
- Do ring one thing at a time with the pen.
- Do tilt strips by a degree or two, then leave them still.
- Do use the pill wipe only between parts.
- Do keep the ribbed texture on every flat colour.
- Do keep 3D toys small, two at most, in the corners.
- Do go back to the strip board at the start of each part, so people know where they are.
- Don't put a strip or panel over the face.
- Don't let labels wobble or drift after they land.
- Don't use smooth rounded boxes for headings. The torn edge is the point.
- Don't tint the presenter to match the orange. Leave the footage as filmed.
- Don't copy the example's words, numbers or name. Copy the look.

## Style values

```yaml
style: Persimmon Tear
format: 16:9, 30 fps
colour:
  main: "#F75A0B"        # swap for your brand colour
  dark: "#0B3A3A"
  soft: "#BFD9D0"
  paper: { cream: "#F8F6F1", squared: "#E7ECEF" }
  small-doses: ["#4B0A3C", "#D5CBE4", "#1A1C1F"]
texture: fine vertical ribs on every flat colour, faint square grid on boards
type:
  serif: Brygada 1918    # free, Google Fonts
    strip-heading: { weight: 700, size: 55-65px at 1080p, orange full stop }
    long-line: { weight: 400, size: 60-115px at 1080p }
  sans: Figtree          # free, Google Fonts
    small: { weight: 400-500, size: 28-34px at 1080p }
strip: { edge: torn on the short sides, tilt: 1-2deg, soft shadow, still once landed }
presenter: { footage: as filmed, punch-ins to make room, face always clear }
motion:
  rip-open: { time: 0.5s, from the middle, white torn rim }
  pen-ring: { time: 0.5s, two loops, overshoots its start }
  bubble: { time: 0.3s, small pop }
  words: { gap: 0.17s, grey to full colour }
  panel: { slide: 0.4s, ease out }
  half-circle-band: { one tile a second }
  pill-wipe: { cover: 0.45s, hold: 0.25s, leave: 0.5s, five rows }
  page-focus: { blur: 0.4s, highlight: 0.4s }
pacing: { cut: 3-5s, presenter: ~50% }
sound:
  voice: leads
  music: very low, ~99 beats a minute
  sfx: optional soft paper sound on the biggest rips
  master: { loudness: -14 LUFS, true-peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/persimmon-tear/) again and compare: every move in your video matches its clip there.
- No strip, panel or sparkle covers the face.
- Every strip rips open on the words it shows.
- Strips stay still once landed.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
