# Copperplate Blur video style

An explainer made of old engravings on flecked cream paper. Soft blurs of colour sit behind the ink, one colour for each feeling. When the story is about thoughts or memory, the page turns black and the blurs become glowing lights. Voice led.

## At a glance

| | |
|---|---|
| **Good for** | Research findings, essays and brand stories about people, trust, memory or decisions. 1 to 6 minutes. |
| **Not good for** | App demos, fast adverts and anything that needs real photos. |
| **Best audience** | Thoughtful viewers on YouTube and LinkedIn who like a well-told idea. |
| **Pros** | Looks costly but uses free pictures and free tools. Works for things you can't film. No image credits to buy. |
| **Cons** | You need to find engravings that suit the story, and it works best with a good voice. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/copperplate-blur
```

Then open and look at every image in `styles/copperplate-blur/examples/keyframes/` and pull a few frames from `styles/copperplate-blur/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/copperplate-blur/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the voice says, from my content, and beside each line write which engraving is on the page and which feeling its colour stands for. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the voice, the pictures and colours timed to it, and quiet music only if I want it, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Paper, lights, colours, words and moves | HTML canvas filmed in Chrome, starting from `kit/film.js` | Required, free |
| Old engravings | Public domain pictures from **Wikimedia Commons** | Use the ones in `kit/tex/e/` |
| Cleaning the scans, drawing the plate | Python with OpenCV (`kit/prep.py`, `kit/plate.py`) | Required, free |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts Source Serif 4 and Hanken Grotesk | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | One idea, and the source of any fact in it | Engravings you already have (scans, 800 px or wider, with their source) |
| Thought leadership | Your point of view in one sentence, and one true example | A quote or note to show in full |

**General vibe:** four to eight engravings from the same period, so they look like one book. Check the licence line on each picture's page and keep the link.

**How much face:** none. This style has no presenter.

**Does not make:** product demo, promo with screens, testimonial, social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, about a made-up guesthouse called Ferrimoor House. The guesthouse, its guests and the note are invented.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (50 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `kit/` | The code for every move | Start from this code. Change the engravings, words and colours; keep the type, timing and softness |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my story, pictures and words, not Ferrimoor House, its woodpecker or its lines.

## Look

- **Frame.** Made for 16:9 at 30 frames a second. For 9:16, stack the half-and-half page: paper on top, lights below.
- **Paper.** Cream with short grey fibres and faint blotches. It is never plain white.
- **Ink.** Engravings are nearly black, with the paper removed so the blur shows through the gaps.
- **Colour.** Always a blur made of overlapping circles, never a hard shape. The one thin red line on the plate is the only exception.
- **Black pages.** The same grain, very faint, with small blurred lights.
- **Edges.** Where an old picture was printed as a rectangle, fade its edges unevenly.

### Colours

- **Cream paper** `#F0EDE4`: the main page, with grey flecks.
- **Ink** `#2B2724`: words and engravings, never pure black.
- **Page black** `#0C0C0C`: pages of light.
- **Rose** `#EA4F86`: trouble, or tension.
- **Amber** `#F2A531`: warmth. Also the last light.
- **Green** `#35C36A`: relief.
- **Violet** `#8D78EA`: discomfort.
- **Blue** `#5A7DF0`: only for the closing colours.
- **Route red** `#C2142F`: the one thin line on the plate.

### On-screen type (set in code)

- **Reading text:** Source Serif 4, weight 450, 46-48 px. Three to five short lines, lined up on the left.
- **Close-up words:** Source Serif 4, weight 450, About 130 px. The same line, after the camera moves in.
- **Caption:** Source Serif 4, weight 450, 58 px. One short sentence under an engraving, centred.
- **Question:** Hanken Grotesk, weight 450, 38 px. Inside a thin outlined box with round corners.
- **Label on the plate:** Source Serif 4, weight 550, 44 px. On a small slip of the same paper.
- **Words on black:** Source Serif 4, weight 450, 50-62 px. Off-white, #EFECE3, in the middle of the lights.
- **Name at the end:** Source Serif 4, weight 480, 118 px. In the middle, with one 42 px line under it.

## Shot types

1. **The ring of lights.** Black page. Forty blurred lights, one for each moment, and a short line in the middle.
2. **The close-up words.** The camera moves into two words. The rest of the sentence fades, and a rose blur spreads behind them.
3. **The engraved scene.** One or two old engravings, a blur of colour that spills behind and over them, one caption.
4. **The plate.** A full-page picture drawn like an engraving, here a hill map, with one thin red line crossing it.
5. **Half paper, half light.** Words on torn-edged paper, lights on black. Both sides use the same colour at the same time.
6. **The filling page.** A small picture in the centre swaps and grows while four colours rise along the bottom.

## Motion and pacing

Calm, with a few quick runs. Between moves, ink and paper stay still and only the colour breathes.

- **Forty lights, then two.** Light up: Lights come on one after another over 1.6 s. Flicker: Each light fades up and down at its own speed. Go dark: All but two fade out in 1.2 s. Stay: The last two keep their colours. They come back later in the film.
- **Into two words.** Read: The note appears line by line, a line every 0.35 s. Move in: The camera goes in to 2.7 times the size in 1.15 s. Fade: The rest of the sentence disappears in 0.75 s. Stain: A rose blur spreads out behind the words for about 2 s. The next scene picks up the same colour.
- **Colour behind the ink.** Ink first: The engraving fades in over 0.45 s. A second one follows about 0.45 s later. Then colour: The blur grows from 72% to full size in about 1 s. Breathe: It keeps changing shape slowly, about 5%, and never stops. Leave: Ink, colour and words fade out together in half a second.
- **One red line.** Cut: One close-up for 1.4 s, then the whole picture. Draw: The red line runs from a dot on the left to the top of the hill in 1.8 s. Glow: A rose blur rises behind the worst point. Finish: The line runs down to a dot on the right, and the blur there is amber.
- **The same colour on both sides.** Slide: The paper slides over the black in 1 s, with a rough torn edge. Read: The answer appears line by line. Mark: Soft colour spreads behind the key words in 0.6 s. Match: The light of the same colour gets brighter while the other gets dimmer.
- **Small to big, while colour fills the page.** Swap: A new bird every 0.6 s, each one bigger than the last. Fill: Rose, amber, green and blue rise along the bottom, left to right, about 0.9 s apart. Hold: The biggest bird stays for about two and a half seconds. Calm down: The bird goes, the colours fade to a quarter, and the name appears.
- **Pacing:** paper for about 45% of the video, black pages for about 30%, half and half for about 25%.

## Sound

- **Voice:** one calm voice leads all the way.
- **Music (optional):** soft, no strong beat, 18 dB or more quieter than the voice.
- **Sound effects (optional):** one small, dry click or paper sound when something appears, well under the voice.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Name the idea in one line, then the three or four feelings in it, and give each feeling a colour. Then two columns: what the voice says, and which picture and colour are on the page. Give the source of every fact. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Engravings.** Find four to eight on Wikimedia Commons from the same period. Check that each is public domain and write down its link.
3. **Shots.** Give every part one of the six shot types.
4. **Cost check.** The pictures and moves spend no credits. Tell me the cost of the voice, if I use one.
5. **Stills.** One finished still per shot, made with the kit.
6. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

7. **Voice.** Make or record it, and get the time of every spoken word.
8. **Pictures.** Clean each scan with `kit/prep.py`. For a full-page plate, change `kit/plate.py` or use a detailed engraving.
9. **Build** each move from `kit/film.js`, each caption and colour on its spoken words.
10. **Render** with `kit/cap.py`, join with ffmpeg and add the voice.
11. **Check** a frame every half second: words are easy to read over the colour, no engraving has a hard cut edge, nothing drifts while it is read.
12. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do give each feeling its own colour and keep it for the whole film.
- Do let the ink appear first and the colour second.
- Do use engravings from the same period, so they look like one book.
- Do on most pages, leave more than half of the paper empty.
- Do between moves, keep paper, words and engravings still. Only the colour breathes.
- Do say where a fact comes from if your video is about research.
- Don't use sharp shapes in bright colours. The one thin red line is the only exception.
- Don't recolour the ink lines. Let the blur show through the gaps instead.
- Don't add shadows, 3D or glossy effects.
- Don't put more than one idea on a page.
- Don't mix in photos, icons or emoji.
- Don't use old pictures without checking that they are free to use.
- Don't copy the example's words, pictures or name. Copy the look.

## Style values

```yaml
style: Copperplate Blur
format: 16:9, 1920 x 1080, 30 fps
colour:
  paper: "#F0EDE4"          # soft blotches, short grey fibres
  ink: "#2B2724"
  black: "#0C0C0C"          # same paper grain, very faint
  feelings: { trouble: "#EA4F86", discomfort: "#8D78EA", relief: "#35C36A", warmth: "#F2A531" }
  page-fill: ["#EA4F86", "#F2A531", "#4FB877", "#5A7DF0"]     # left to right, along the bottom
  route: "#C2142F"
type:
  words: Source Serif 4, weight 450     # free, Google Fonts
  questions: Hanken Grotesk, in a 2.4px outlined box, radius 22px
  reading: 46-48px
  caption: 58px, centred, y 975px
engravings:
  prepare: { grey scan, paper removed, ink on clear }
  height: 400-800px in scenes, 260-690px in the picture run
  edges: ragged fade where the old picture was cut square
  blend: multiply
blur:
  shape: { 3 overlapping circles, radius 270-330px in scenes, 350-410px for page fills }
  softness: 66px on scenes, 76px behind words, 62px on the plate, 84px for page fills
  on-paper: multiply
  on-black: screen
  breathing: about 5%, slow
moves:
  lights-on: { 40 lights, 0.028s apart }
  lights-off: { all but two, 1.2s }
  push-in: { x2.7, 1.15s, slow-fast-slow, others fade 0.75s }
  stain: { rose blur behind two words, spreads for 2s }
  ink-in: 0.45s fade
  colour-in: { starts 0.35s after the ink, 1s, grows from 72% }
  plate: { 1 close-up of 1.4s, then the whole plate }
  route: { 1.8s to the top, 1.3s to the end, 5.5px line }
  paper-slide: { 1s, rough torn edge }
  marker: { blurred 9px, 0.6s fade }
  picture-run: { one every 0.6s, each one bigger }
pacing: { paper: about 45%, black: about 30%, half and half: about 25% }
sound:
  voice: one calm voice, leads all the way
  music: soft, no strong beat
  sfx: small clicks and paper sounds, optional
  master: { loudness: -14 LUFS, true-peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/copperplate-blur/) again and compare: every move in your video matches its clip there.
- Each feeling has the same colour from start to end.
- Every engraving is free to use, and its link is saved.
- Every fact has a source.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
