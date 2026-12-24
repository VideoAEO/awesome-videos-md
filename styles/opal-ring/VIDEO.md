# Opal Ring video style

A bright, calm launch style for AI tools and software. Everything sits on a flat pale grey stage. A soft ring settles and becomes the O of the product name, with small black dots running round the letters and a blue glow trailing behind each one. Behind the white shapes sits a soft opal glow of mint, sky, lilac and blue. Short scenes follow: frosted glass capsules and bubbles that type, mono "+ Name" pills on a gradient panel, glass columns that fill with light, and a thin blue line that draws a loop.

## At a glance

| | |
|---|---|
| **Good for** | Launch and feature teasers for AI tools, assistants and software, 20 to 40 seconds. |
| **Not good for** | Long explainers, talking-head videos and loud sales videos. |
| **Best audience** | Buyers of modern software and AI tools: on a home page, a launch post or LinkedIn. |
| **Pros** | Bright, calm and clearly premium. Everything is drawn in code, so it needs no image or video tool and every word stays sharp. |
| **Cons** | Carries only a few words at a time. Works best with a product name that has round letters. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/opal-ring
```

Then open and look at every image in `styles/opal-ring/reference/` and pull a few frames from `styles/opal-ring/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/opal-ring/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code, on the strongest model you have) | Required |
| Rings, dots, glow, glass cards, pills and every word | **Code: HTML canvas and CSS in headless Chrome** (Playwright), starting from `kit/` | Required, free |
| Music and sound effects | `sounds/` (music, a soft pip, a spark, a key tap and an airy drift). Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`) | No voice, as in the example. Or record the script yourself |
| Assembly | ffmpeg, Python with OpenCV and NumPy, the Outfit and DM Mono fonts (in `kit/fonts/`) | Free |

No image or video model is needed: everything is drawn in code. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, product demo, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, what it does in one line, one short rule or prompt a user would type, three numbers it improves, and three or four things it connects to | A logo or mark (SVG), brand colours, a web address |
| Product demo | The same as a promo, plus one short example of a question and the answer the product gives, and the three or four steps of its loop | A real customer question (with permission) |
| Social short | Product name and one line | Three numbers |

**General vibe:** this style shows no real product screens, so it never needs screenshots. Never show made-up figures as if they were real ones about my product: the three numbers must come from me.

**Does not make:** screen tutorials, explainers with long text, thought leadership or testimonial (no faces). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up AI support inbox called "Orba" that answers refund and order questions, with a made-up customer, Mira. Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (26 s, 16:9, music and soft effects, no voice) | Watch it first, start to end. Pull a frame every half second to see how each move builds |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moves caught halfway | The target for the ring settling into the name, the pills on the panel, the capsule typing, the chosen answer filling with light, the columns filling and the line drawing the loop |
| `kit/` | The code for all seven moves | Start from this code. Change the words, numbers, colours and name; keep the timing and easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product, my words and my numbers, not Orba, Mira or the refund question.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 and 4:5, stack the name word on two lines if it is long, put cards and columns in the middle, and keep 8% margins. Sizes below are for 1920x1080; scale them to the short side.
- **The stage.** Flat pale grey `#D8D8D8`, almost empty, with a very fine grain (about 2%) so the glow never bands. No dark scenes.
- **Opal glow.** Soft blurred blobs of mint `#9FE3D8`, sky `#A8D2EE`, lilac `#B9B4F2`, blue `#6E84F0` and a touch of sun `#EEEAC6`. The glow sits behind white shapes and inside rings, never on its own across the frame.
- **Rings.** White strokes about one twelfth of the letter height, with the glow inside. Small black dots (6 to 7 px) run round them, each with a blue glow trail about 60 degrees long.
- **Glass.** Frosted white cards and capsules, radius 24 px, a white inner edge, and a floor of lilac then mint light. Text on them is near black `#1A1A1E`.
- **Panel.** One wide gradient panel, violet `#9C7CF4` to blue `#7E92EE` to sky `#9CCDEA` to mint `#B5E9DF`, top left to bottom right, colours drifting slowly inside.
- **Pills and margins.** Pale grey-white pills, fully rounded, with DM Mono capitals like "+ INBOX". Thin 1 px grey hairlines `#9C9C9C` with tick marks and tiny mono notes. White dot grids that fill corner first.
- **Brand colours.** If I said yes to a site's brand, swap blue and lilac for its main colours when they are light and cool; otherwise keep the opal set and say why.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Fonts:** Outfit for words, DM Mono for labels (both free, Google Fonts, in `kit/fonts/`).
- **Name word:** Outfit ExtraLight to Light, about 390 px, white hollow letters with the glow behind and dots running on the bowls.
- **Title beside glass:** Outfit Light, about 185 px, near black, one word.
- **Card text:** Outfit Regular, 30 to 32 px, near black on frosted white, types in.
- **Pills and stops:** DM Mono Medium, capitals, 16 to 20 px, letter spacing 0.07 em.
- **Margin notes:** DM Mono capitals, about 10 px, grey beside hairlines.

## Motion and pacing

- **Name:** one soft, oversized ring sharpens and shrinks to size in about 0.9 s, slides left to become the O, and the other letters slide in from the right, 0.07 s apart, tinted cyan until they land. Dots lap the bowls every 1.2 to 1.5 s.
- **Pills on a panel:** the panel sharpens from a blur in 0.45 s; "+ Name" pills pop in on a diagonal, about 0.36 s apart; a white dot grid fills beside it, corner first.
- **Capsule:** a small ring swells, then stretches sideways into one long glass capsule in about 0.65 s. The rule types along it at about 30 letters a second over a thin ruler. The round send dot dips 6% and fills with lilac to mint light, a thin ring pulses out, then the capsule draws back into a ring.
- **Answer:** a message bubble blurs in from the left in 0.4 s; three answers wait as small glass rings, 0.12 s apart; the chosen one grows and fills with opal light while the others shrink to dots over 0.5 s; a reply bubble grows out of it in 0.45 s and types at about 34 letters a second.
- **Columns:** one word blurs in from the left; three tall glass columns rise from a blur 0.14 s apart and fill from the bottom with mint to lilac light over about 1.3 s while their numbers count.
- **Loop:** one dot and one mono label; a blue line swoops in from the bottom corner in about 0.4 s, runs once round a circle in about 1.6 s with each stop popping in as it passes, then thickens into the white ring with the glow inside.
- **Between scenes:** a soft blur dissolve of 0.2 s. At most two hard cuts in a film.
- **Pacing:** the name holds 4 to 7 s; each card or panel 3 to 4 s; 25 to 40 s in all.

## Sound

Our example has no voice: one bright electronic track and about 38 soft effects in 26 seconds.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. Tell me which voice you are using when you show the script. With a voice, keep the music about 15 dB under it and keep only the pips and the spark.
- **Music:** `sounds/music.ogg`, bright electronic, about 144 beats a minute, no vocals. Fade it in over 0.3 s and out over 1.6 s.
- **Sound effects (in `sounds/`):**

  | Sound | Use it for |
  |-------|------------|
  | `pip` | A pill, card or column landing; a stop on the loop |
  | `spark` | The send press, the end card |
  | `keytap` | Each tick while text types |
  | `drift` | The ring settling, the line swooping in, scene changes |

- **Mix:** about -15 LUFS, true peak -1.5 dB or lower. The music sits 8 dB down and the effects 15 to 27 dB down before the mix is normalised (`kit/assemble.py`). Measure the result and turn it down if it lands louder.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: the product name, one rule or prompt a user would type (under ten words), one short question and the product's answer (under fifteen words each), three numbers with short labels, three or four "+ Name" sources, three or four loop steps, and the web address for the end card. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per shot: the move, the words, the length, the sound. Save it as `storyboard.md`.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one.
4. **Sheet.** Render one frame per shot with `kit/cap.py <move> <seconds> <dir> <frame>`, number them, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Moves.** Adapt the pages in `kit/`: `name`, `sources`, `prompt`, `draft`, `metrics`, `cycle`, `close`. Each draws one exact moment with `render(t)`; the words and timings are at the top. Look at a few stills of each before rendering all of it.
6. **Voice,** if there is one, in one take. Fit the holds to it.
7. **Render and join** with `cap.py` and `assemble.py` (see `kit/README.md`). Our order: name, sources, prompt, draft, metrics, cycle, close.
8. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do keep the stage pale grey and almost empty; the glow is the only colour.
- Do put the glow behind or inside white shapes, never loose across the frame.
- Do run small black dots with blue trails round every ring.
- Do blur things in and let them settle; nothing should snap.
- Do keep labels in DM Mono capitals and words in light Outfit.
- Don't use dark scenes, heavy shadows or saturated blocks of colour.
- Don't put more than one short line on a card.
- Don't show real product screens or made-up figures as if they were real.
- Don't cut hard more than twice in a film.
- Don't copy the example's Orba, Mira, refund question or words. Copy the look.

## Style values

```yaml
style: Opal Ring
format: 16:9
stage: { bg: "#D8D8D8", flat, a very fine grain to stop banding }
glow: { colours: [mint "#9FE3D8", sky "#A8D2EE", lilac "#B9B4F2", blue "#6E84F0", sun "#EEEAC6"], blur: very soft, sits behind shapes }
colour:
  text: "#1A1A1E"
  white: "#FFFFFF"
  hairline: "#9C9C9C"
  panel: { gradient: [violet "#9C7CF4", "#7E92EE", sky "#9CCDEA", mint "#B5E9DF"], direction: top left to bottom right }
type:
  font: Outfit            # free, Google Fonts
  labels: DM Mono         # free, Google Fonts, capitals
  ring-word: { weight: 250-300, size: 390px at 1080p, colour: white, hollow letters }
  title: { weight: 250-300, size: 185px at 1080p }
  card: { weight: 400, size: 30px at 1080p }
  label: { weight: 500, size: 16-20px at 1080p, letter-spacing: 0.07em }
objects:
  ring: { white stroke about 1/12 of the letter height, glow inside }
  dot: { black, 6-7px at 1080p, blue glow trail about 60 degrees long }
  card: { frosted white, radius 24px at 1080p, lilac then mint floor, white inner edge }
  pill: { pale grey-white, fully rounded, mono capitals, "+ Name" }
  hairlines: { 1px grey, tick marks at the ends, tiny mono notes }
  dot-grid: { white circles, fills corner first }
motion:
  dot-lap: 1.2-1.5s
  ring-settle: { from: big and soft, time: 0.9s, ease-out }
  letters-in: { gap: 0.07s, time: 0.5s, tint: cyan until landed }
  grow-into-card: 0.6s
  blur-in: { blur: 10px to 0, time: 0.3-0.45s }
  pill-pop: { gap: 0.36-0.4s, time: 0.3s }
  typing: 25-40 letters a second
  button-press: { dip: 6%, fill: lilac to mint, spark }
  cuts: blur dissolve 0.2s, at most two hard cuts
pacing: { opening-word: 4-7s, card-or-panel: 3-4s, total: 25-40s }
sound:
  music: { bright electronic, 140-150 beats a minute (or half-time), no voice }
  sfx: [click and sparkle on press, typing ticks, soft pop per pill, one long whoosh]
  master: { loudness: -15 LUFS, peak: -1.5dB }
voice: optional
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/opal-ring/) again and compare: every move in your video matches its clip there.
- The dots run smoothly round the rings, and no frame repeats or jumps (compare each frame with the one before).
- Settled words don't shake or drift (see "Nothing ever shakes" in `playbook.md`).
- The glow never bands (keep the fine grain) and the stage stays pale grey.
- The typing reads at a natural speed and every word is spelled right.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every number about my product came from me.
- The final file plays from start to end with sound.
