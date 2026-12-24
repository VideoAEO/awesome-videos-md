# Charcoal Fold video style

Blocks, letters and patterns that look drawn in charcoal and cut from printed paper, on an off-white page. The drawings change 12 times a second, like stop motion, while clean app cards sit on top and move smoothly at 24. One simple solid is the hero: it swallows scraps and gives back neat tiles, changes its pattern on every beat, and at the end unfolds to show the logo on bare paper.

## At a glance

| | |
|---|---|
| **Good for** | Launches of software for knowledge work: planning, legal, research, finance, design. 30 to 60 seconds. |
| **Not good for** | Tutorials, long screen demos, talking-head videos. |
| **Best audience** | Buyers and teams, on a launch page, LinkedIn, YouTube or an event screen. |
| **Pros** | Looks hand-made and expensive, yet it is all code: no image or video model, and it renders in about a minute. |
| **Cons** | Busy frames need care, or the message gets lost. A new hero shape or scene takes some drawing in code. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/charcoal-fold
```

Then open and look at every image in `styles/charcoal-fold/reference/` and pull a few frames from `styles/charcoal-fold/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/charcoal-fold/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the on-screen words from my content (this style has no voice unless I ask for one) and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with on-screen words and music (no sound effects, and a voice only if I asked for one), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code; the example was made on **Claude Opus 5.6**) | Required |
| Textures, blocks, letters, app cards | **Python** with NumPy, OpenCV and Pillow, starting from `kit/` | Required, free |
| Your product's screens | Screenshots you send, redrawn as clean cards | Made-up screens in the same style (general vibe only) |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have |
| Assembly | ffmpeg, the Newsreader and Hanken Grotesk fonts (in `kit/fonts/`) | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, thought leadership, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), 2 to 4 screenshots of the product (1600 px wide or more), and the one question or job it handles | Brand colour, a shape that stands for the product |
| Thought leadership | The idea in one sentence, and the messy thing and the clear thing it turns into | A logo |
| Social short | None in general vibe | A logo |

**General vibe (no screenshots):** thought leadership and a social short can use made-up screens. Never show made-up figures as if they were real ones about my product.

**Does not make:** product demo, tutorial, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up planning helper for builders called "Hodderly". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (35 s, 16:9, with the style's music) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moments caught mid-move | The target for the tall letters, the tiles, the dive, the new prints, the unfolding and the logo |
| `kit/` | The code for every scene and texture | Start from this code. Change the hero shape, the words and the screens; keep the textures, the 12-a-second rule and the timing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product, my words and a shape that fits it, not our house and stairs.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 24 frames a second. For 9:16, split the street over two rows and keep the hero shape in the top half.
- **Paper.** Off-white `#F1F0F0` with faint smudges and specks. Leave plenty of it empty.
- **Drawn surfaces.** Every block, letter and shape has a texture: rubbed charcoal, scratches, hatching, brush bands, print grain, woven dashes. Never a flat fill.
- **Edges.** Slightly rough, with a thin ink outline that is a little uneven.
- **Blocks.** Simple solids seen from a little above: a gabled house, an arch, stairs, a wedge. Front, side and top each get a different texture.
- **Colour.** Charcoal `#2E2D2E` and paper do most of the work. Aubergine, plum, lilac, dusty pink, mint, bottle green and oat come in as textures. Brick `#8D5241` (or my brand colour) is used in small doses.
- **Pencil lines.** Thin ruled lines, small corner marks and grids tie the pieces together. They draw on from one end.
- **App cards.** Pure white, sharp, small rounded corners, soft shadow, no texture. A serif for titles and a sans for the rest.
- **The hard-light opening.** Black, white and grey only, on rough stone, with long straight shadows.

### On-screen type (set in code)

- **Drawn letters:** Newsreader ExtraBold, up to 900 px at 1080p, filled with charcoal.
- **App headline and logo:** Newsreader Medium, about 46 px and 104 px.
- **App text:** Hanken Grotesk Medium, 17 to 21 px.
- Both fonts are free (Open Font License) and are in `kit/fonts/`.

## Motion and pacing

- **12 and 24.** Drawn parts change on every second frame. App cards, their words and the cursor move on every frame. Keep the two apart: that contrast is the style.
- **Boil.** Each texture has three takes. Move to the next take every fourth frame, so surfaces flicker gently.
- **Letters:** eight printed squares, one giant letter each, wipe in 0.1 seconds apart, then change print and crop. At 1.8 seconds one hard cut clears the page. The second word rises from a ground line as tall stretched letters, with pencil height marks, and settles to plain type by 3.7 seconds.
- **Scraps to tiles:** scraps curve into the block for about 3 seconds. Small squares fall out, slide to their place and grow into pattern tiles. Then the block turns, faces us and fills the frame in 0.6 seconds.
- **App window:** fades up in 0.4 seconds, the headline types on in 0.85, a dark side bar drops down, the question types and the cursor glides to the button.
- **Fast swaps:** three shapes on three panels, the outer two shrinking into the middle one, then a new shape and backdrop on every beat (0.6 seconds). Each turn starts fast and slows, in the opposite direction to the one before.
- **Street:** five blocks spring up from one ground line 0.1 seconds apart, and a card hangs above each on a pencil line. Every block changes its print in a ripple at 1.8 and 3 seconds, and the cards flip over one by one.
- **Unfold:** the block turns on a dark stage, lines of light run out from its corners, its walls fold down in 1.2 seconds and slide off, and the logo lands on bare paper.
- **Cuts, not fades,** between drawn scenes.
- **Pacing:** scenes of 4 to 6 seconds, each starting on a beat, 30 to 60 seconds in all.

## Sound

Music only. There are no sound effects.

- **Music:** quick, steady and electronic, about 100 beats a minute. Use `sounds/music.ogg` unless I ask for a new one. Its beat falls every 0.6 seconds, with a strong one every 2.4, so start scenes and swaps on them.
- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. With a voice, keep the music about 14 dB quieter than it.
- **Mix:** about -15 LUFS, true peak -1.5 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: the hero shape and why it fits my product, the messy word and the clear word it turns into, the question typed in the app, the street's main card and its four side cards before and after, and the logo line. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Kit.** Run `python3 kit/textures.py` once. Add my hero shape beside `GABLE` in `kit/draw.py` as a flat outline; `solid()` gives it depth.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one.
4. **Stills.** One or two per scene with `python3 kit/sheet.py <scene> 1.0,2.5`.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Timing.** Set each scene's length and beats in `WARP` in `kit/scenes.py`.
7. **Render** with `python3 kit/render.py`.
8. **Join** with `bash kit/film.sh sounds/music.ogg 0 out`.
9. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do change the drawn parts only 12 times a second. That is what makes it feel made by hand.
- Do give every drawn surface a texture: charcoal, scratches, print grain, brush strokes.
- Do keep the app cards clean, sharp and smooth, so they stand apart from the drawings.
- Do pick one main shape and keep bringing it back.
- Do start scenes on the music's beat.
- Do follow a full frame with an empty one, and finish on a logo on bare paper.
- Do cut straight from one drawn scene to the next.
- Don't fill large areas with flat, bright colour.
- Don't put texture on the app screens or their words.
- Don't let every scene be busy.
- Don't smooth the drawings to 24 pictures a second.
- Don't use soft fades between drawn scenes.
- Don't copy the example's house, words or name. Copy the look.

## Style values

```yaml
style: Charcoal Fold
format: 16:9, 24 fps
colour:
  paper: "#F1F0F0"
  charcoal: "#2E2D2E"
  aubergine: "#392E37"
  plum: "#40375A"
  lilac: "#B9B1CB"
  dusty-pink: "#DBCACD"
  mint: "#CBDAD7"
  bottle-green: "#2D3C39"
  oat: "#DFDBD3"
  accent: "#8D5241"       # brick, in small doses
type:
  serif: Newsreader       # free, Google Fonts: drawn letters, headline, logo
  sans: Hanken Grotesk    # free, Google Fonts: everything in the app
texture:
  every drawn surface: one of 46 textures, 3 takes each
  redraw: a new take every 4 frames
  edges: slightly rough, thin ink outline
motion:
  drawings: 12 a second   # each one held for 2 frames
  app and cursor: 24 a second
moves:
  letters: { squares 0.1s apart, cut to the tall letters: 1.8s, settled: 3.7s }
  scraps-to-tiles: { scraps: about 3s, dive: 0.6s }
  fast-swaps: { three shapes: 1.8s in all, then a swap every 0.6s }
  street: { blocks 0.1s apart, new prints at 1.8s and 3.0s }
  unfold: { light: 1.6s, open: 1.2s, logo: 3.0s }
pacing: { beat: 0.6s, most scenes: 4-6s, total: 30-60s }
sound:
  music: { quick, steady, about 100 bpm }
  sfx: none
  master: { loudness: -15 LUFS, true-peak: -1.5dB or lower }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/charcoal-fold/) again and compare: every move in your video matches its clip there.
- Step through a drawn scene frame by frame: the picture changes on every second frame. The app cards move on every frame.
- No drawn surface is a flat colour, and no app card has texture on it.
- No texture shows a mirrored seam or stretched grain on a large shape.
- Every line of text is whole: nothing clipped at the edge of a card.
- Scenes start on the music's beat.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
