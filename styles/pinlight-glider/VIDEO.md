# Pinlight Glider video style

A software launch told in light. A paper dart leads thin coloured trails across a dark stage, and each trail opens into a glowing white card that names one job done. Lit words land one per beat, each bigger than the last, until the trails join into a line that rises like a sun and floods the frame white. Clean pages follow: one short line, one blue word, tiles in orbit. Then night again: switches flip on, the dot of a question mark drops onto a floor of tiny lights, the floor swings up, and the dart lands as your logo.

## At a glance

| | |
|---|---|
| **Good for** | Launching software that does work for people: assistants, automations, booking or support tools. 30 to 60 seconds. |
| **Not good for** | Detailed tutorials, physical products, talking-head videos. |
| **Best audience** | Business buyers on a website, YouTube, LinkedIn or an event screen. |
| **Pros** | Looks like a big launch film with free tools only: no image model, no video model, no 3D program. Very few words to write. |
| **Cons** | Needs music with a clear beat. Little room for detail about how the product works. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/pinlight-glider
```

Then open and look at every image in `styles/pinlight-glider/reference/` and pull a few frames from `styles/pinlight-glider/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/pinlight-glider/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the font, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full script from my content and show it to me as text: the words on screen for each scene, and the voice lines if I want a voice. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with on-screen words, music and the voice if there is one, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Every picture | **Canvas drawing in headless Chrome** through Playwright, starting from `kit/` | Required, free |
| Font | Figtree, included in `kit/` | Already included |
| Icons | Lucide outlines, included in `kit/icons.js` | Already included |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, or record the script yourself |
| Assembly | ffmpeg | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, thought leadership, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), 4 jobs the product does (2 to 4 words each) and 3 to 5 true promises or facts | Up to four brand colours, 1 or 2 clean screenshots (1600 px wide or more) for the white pages, names of tools it works with |
| Thought leadership | The idea in one sentence and 3 short points | A logo |
| Social short | Product name, a logo and 2 jobs it does | A brand colour |

**General vibe (no product files):** thought leadership can use a made-up product. Never show made-up facts as if they were real ones about my product.

**Does not make:** product demo, explainer, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up night helper for hotels called "Wrenlow". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (36 s, 16:9, with the style's music) | Watch it first, start to end. Step through the swaps between dark and light frame by frame |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moments caught halfway | The target for the opening glow, a card opening, the sunrise, the tiles bursting out, the ripple on the floor and the end card |
| `kit/` | The code for every scene | Start from this code. Change the words, colours, icons and logo. Keep the light and the timing |

The video in `examples/preview.mp4` is the source of truth for the look. Copy the look, not the content: use my product and my words, not our hotel helper.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, stack the cards and switches one per row, turn the figure of eight upright, and set words smaller.
- **Dark stage.** Near-black navy `#05070D` with one or two very soft colour washes at the edges and a few drifting specks. Most of the frame stays empty.
- **Light.** Four colours: azure `#3A86FF`, rose `#FF4F87`, amber `#FFB13D`, mint `#2CE0B4`. On the dark stage they only appear as light. Use my brand colours if I have them, the strongest one first.
- **Trails.** A thin bright line with a wide soft glow, a white dot at its head, fading to nothing at its tail.
- **Cards.** White, fully rounded, 100 px high, a colour glow behind. Inside: a coloured circle with an icon, a short label, and a small tinted pill with one detail.
- **The dart.** A folded paper dart with real faces, white on top and azure below. It banks and rolls as it flies. It is small, 115 to 230 px long on screen (60 to 130 in the code), and ends as my logo or sits beside it.
- **Floor of lights.** A square grid of tiny white dots on a flat floor. From low down it runs to a horizon. From above the dots sit 240 px apart.
- **White pages.** `#F6F7FB`, flat and clean, no glow, dark ink `#14161F`, one word in azure.
- **Blue pages.** Azure in the top left to lilac `#A6A0FF` in the bottom right.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Figtree Medium (free, Google Fonts), letter gap -0.022em.
- **Beat words:** 250, 370 and 540 px at 1080p, white with a soft glow.
- **Opening words:** 400 px. **Lit lines:** 190 to 300 px. **End card name:** 210 px SemiBold. **Page lines:** 196 px. **Lists:** 190 px. **Cards and switches:** 30 to 54 px.
- Two to four words a line.

## Motion and pacing

- **Beat:** find the length of one beat first. Every scene lasts a whole number of beats. Line up the music's lift with the first big word.
- **Opening:** two huge words, too big for the frame. The camera pulls back in 1.7 seconds while a colour glow slides along the bottom edge.
- **Trails and cards:** a trail runs for about a second, then its card opens left to right in 0.4 seconds. A new card about every 0.9 seconds. The camera slides the whole time and whips away on the last half beat.
- **Beat words:** each lands slanted, slides 190 px and settles in 0.3 seconds.
- **Sunrise:** the four trails join into one line, the word sinks behind it, and the line swells into a white flood in 1.5 seconds.
- **White page:** two stacked lines, set left. Letters clear from a blur in 0.6 seconds, colour runs across the key word in 0.5, then the blue full stop swells and covers the page in 0.7.
- **List:** one word stays put and three endings roll past beside it like a drum. Each step rolls in 0.2 seconds and holds for about half a second.
- **Tiles:** letters fly out in half a second and 17 tiles land on a figure of eight. A label sits in each loop and changes once. The camera then dives into the one dark tile.
- **Switches:** the knob crosses in 0.65 seconds and uncovers the words. The first is close up, then four more flip 0.2 seconds apart as the camera pulls back.
- **Floor:** a short question. The dot of its question mark hops off and drops, a coloured ring spreads through the dots, the camera swings to straight above in 1.3 seconds, lines run from dot to dot, and the answer lands beside them. Then fly through a letter into white.
- **Close:** the dart crosses the white page with four short trails, lands, and the name clears below it.
- **Motion blur:** average 5 to 12 slices of time in the fast moments, one in the rest.

## Sound

Music only. No sound effects.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, default settings, normal speed. Keep the music about 14 dB quieter than it.
- **Music:** use `sounds/music.ogg` unless I ask for a new one. It runs at 114 beats a minute (0.5264 seconds a beat), and its bass comes in 7.9 seconds from the start.
- **Mix:** about -16 LUFS, true peak -1.5 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: an opening of two words, four cards (label plus one detail), three beat words, a page line with its key word and a list of three, one line for the tiles with four labels, five promises for the switches, a short question and its answer for the floor (the answer has to start with "o", because the camera flies through that letter), and the name. For **thought leadership**, use the 3 points as the list and 3 to 5 short claims as the switches. For a **social short** (15 to 20 seconds), keep only `open`, `relay` with 2 cards, `beat` and `close`. If I gave you fewer promises than switches, show fewer switches. Never make one up. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Copy the kit** and put my words in `COPY` at the top of `kit/scenes.js`, my colours at the top of `kit/engine.js`, and my logo in `S.close`.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one.
4. **Sheet.** Render one frame per shot with `render.py`, number them, show them to me beside `examples/keyframes/` and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Fit to the music.** If the music changes, measure its beat, set `B` in both `kit/engine.js` and `kit/assemble.py` (and any changed scene lengths in `DUR` and in `ORDER` in `assemble.py`), and line its lift up with the start of the beat scene.
6. **Render** every frame and join them (see `kit/README.md`).
7. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do cut on the beat. Pick the music first and time every scene to it.
- Do keep most of a dark frame empty, so the lights stand out.
- Do use the four colours only as light on the dark stage: trails, glows and switches.
- Do make every swap from dark to light an event: fly through a letter, let a beam flood the frame, or let a full stop swell over the page.
- Do put one word in blue on a white page and leave the rest in dark ink.
- Do give the dart a job. It leads the eye to the next card, then lands as your logo.
- Don't write long lines. Two to four words is enough.
- Don't glow on white pages. Keep those flat and clean.
- Don't show all the cards at once. One opens, then the next.
- Don't stay on the dark stage for more than about 15 seconds without a break.
- Don't copy the example's words, name or logo. Copy the look.

## Style values

```yaml
style: Pinlight Glider
format: 16:9, 1920x1080, 30 fps
colour:
  night: "#05070D"
  page: "#F6F7FB"
  ink: "#14161F"
  lights: { azure: "#3A86FF", rose: "#FF4F87", amber: "#FFB13D", mint: "#2CE0B4" }
  blue-page: ["#2F7BFF", "#3F85FF", "#A6A0FF"]   # top left to bottom right
type:
  font: Figtree Medium       # free, Google Fonts
  letter-gap: -0.022em
  beat-words: [250px, 370px, 540px]
  lit-line: { size: 190-300px, glow: 24px blur at 80% }
  page-line: { size: 196px, left, two rows, one word in azure }
beat: 0.5264s                # 114 bpm; every scene is a whole number of beats
moves:
  letters-in: { from blur, left to right, 0.6s }
  trail: { line: 4.5px, glow: 30px, head: white dot + 190px colour glow }
  card: { opens: 0.42s, height: 100px, new one every: 0.9s, tick after: 0.58s }
  beat-word: { slant: 0.34 to 0, slide: 190px, settle: 0.3s }
  sunrise: { join: 0.6s, flood: 1.5s }
  full-stop: { swells to cover the page: 0.7s }
  list-step: { roll: 0.2s, hold: 0.4s }
  tiles: { count: 17, size: 116px, burst: 0.5s, path: figure of eight }
  switch: { flip: 0.65s, next one after: 0.18s }
  floor: { drop: 0.4s, swing: 1.3s, plan lines: 1s, dot spacing from above: 240px }
  fly-through: { 1.2s, slow then very fast }
motion-blur: 5-12 slices a frame, only in fast moments
pacing: { scenes: 2.5-6.5s, dark-light swap: every 4-15s, total: 30-60s }
sound:
  music: { light electronic, 100-120 bpm, bass enters on the first big word }
  sfx: none
  master: { loudness: -16 LUFS, true-peak: -1.5dB }
voice: none (optional)
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/pinlight-glider/) again and compare: every move in your video matches its clip there.
- Every line stays on screen, complete, for at least half a second.
- No label runs outside its card, switch or loop.
- Big words land on the beat, not near it.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every fact about my product came from me.
- The final file plays from start to end with sound.
