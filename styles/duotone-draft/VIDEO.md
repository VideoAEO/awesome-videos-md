# Duotone Draft video style

Clean two-colour drawings turn into the real thing while the camera keeps moving. A line becomes a lens. The lens turns real, opens, and lets the camera through. Five small machines sit on a board of coloured tiles. One of them grows into a full-size water wheel, turns real with water pouring through it, and turns back into a drawing. The camera follows the water down the page into a mountain valley, where a train crosses a tall stone bridge. A clear glass ring slides over the closing sentence and stops beside the name.

## At a glance

| | |
|---|---|
| **Good for** | Launches of software, engineering tools, AI and research, 30 to 80 seconds. Any story about going from an idea to a real thing. |
| **Not good for** | Tutorials, screen demos, talking-head videos. |
| **Best audience** | Technical buyers, press and early users, on a launch page, YouTube, LinkedIn or an event screen. |
| **Pros** | Makes a complex product easy to picture. Free tools only: no image or video model. Few words, so it works in any country. |
| **Cons** | Slow to render: about three hours for 38 seconds on a computer with no graphics card. Every scene needs its own 3D model. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/duotone-draft
```

Then open and look at every image in `styles/duotone-draft/reference/` and pull a few frames from `styles/duotone-draft/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/duotone-draft/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6**: it writes the 3D scenes, and this style depends on them) | Required |
| The 3D scenes, and the lifelike frames | **Blender** through its Python module (`pip install bpy`), starting from `kit/` | Required, free |
| The drawings, the change between drawn and real, the words | **Python** with NumPy, OpenCV, OpenEXR, Numba and skia-python, starting from `kit/ink.py` and `kit/film.py` | Required, free |
| The shape of your product | Photos or a 3D file (STEP, STL, OBJ or GLB) you send | Made-up objects in the same style (general vibe only) |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have |
| Assembly | ffmpeg, the Albert Sans font | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, thought leadership, explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), 3 or 4 things the product helps people make, and one short sentence for each | Photos or 3D files of those things, brand colours |
| Thought leadership | The idea in one sentence and 2 or 3 objects or places that show it | A logo |
| Explainer | The one machine or system to explain, and what its main parts do | A logo, photos of the parts |

**General vibe (no product photos):** use made-up objects that stand for the idea. Never show made-up figures as if they were real ones about my product.

**Does not make:** product demo, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up design tool called "Orrelda". 

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (38 s, 16:9, with the style's music) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moments caught mid-move | The target for the line drawing itself, the changes from drawn to real, the slide down the page and the glass ring |
| `kit/` | The code for every scene | Start from this code. Change the objects, places and words; keep the two-pass drawing, the sweep and the timing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my objects and my words, not our lens, wheel, bridge and ring.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 24 frames a second. The kit is set to 1280x720. For 1920x1080, set `r.resolution_x,r.resolution_y` in `kit/core.py` and `W,H` in `kit/film.py`, and multiply the word sizes and positions in `film.py` by 1.5. For 9:16, put the object in the lower two thirds and the sentence above it.
- **One scene, two pictures.** Build each scene once in Blender. Render it as a lifelike picture, and also as plain data (position, direction and part number for every pixel). Python turns the data into the drawing. The two always line up.
- **The drawing.** Nearly white paper with a faint grid. One dark ink for lines. Three flat tones per part. One bright accent for the parts that matter. A line on every fold, a thicker one round the outside.
- **Extra lines.** Rings and spokes on glass, height lines on hills, a mesh on the closing ring. They sit on the surface and move with it.
- **Ink pairs.** Green `#0A5C44` with pink `#F0609E`. Burgundy `#6A1230` with sky blue `#5CC8F0`. Burnt orange `#8F3410` with gold `#FFC52E`. One pair per chapter.
- **The real version.** Natural materials, one warm main light, shallow focus, and something alive in it: mist, window shadows, reflections, running water.
- **Tile board.** Coloured tiles with small square handles on the corners, one small machine on each, a label under it, and a ribbon of fine lines that ties them together.

### On-screen type (set in code)

- **Font:** Albert Sans (free, Google Fonts).
- **Sentences:** SemiBold, 84 to 87 px at 1080p, one or two short lines. Near black on paper and over pale mist, white on dark lifelike shots with a soft dark corner behind it.
- **Name:** Bold, about 155 px at 1080p, once, at the end.

## Motion and pacing

- **Line to solid:** a cursor draws half the outline in about 1.1 seconds. It spins once round its centre line and leaves a solid.
- **Parts:** slide in 0.07 seconds apart, very fast then very slow.
- **Drawing to real:** a soft slanted front crosses the frame in 1.2 seconds. Its edge is about a fifth of the frame wide and a little uneven. The camera keeps moving.
- **Landscape to real:** the same change, but from far to near, in 1.4 seconds.
- **Between places:** never cut. Open the lens to white, dive at a tile until its small machine becomes the full-size drawing, follow falling water down the page, rise into a cloud.
- **Glass ring:** crosses the sentence in about 2 seconds, bends the letters, and settles beside the name. Then it turns into a mesh of lines that changes ink every 0.65 seconds.
- **Words:** fade in one by one, 0.34 seconds each, 0.085 seconds apart, rising a few pixels.
- **Pacing:** swap between drawn and real every 2 to 6 seconds, 30 to 80 seconds in all.

## Sound

Music only. There are no sound effects.

- **Music:** light and electronic, with a soft start. Use `sounds/music.ogg` unless I ask for a new one. Its beat enters at 5.1 seconds: start the first change from drawn to real there.
- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. With a voice, keep the music about 14 dB quieter than it.
- **Mix:** about -15 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: the opening line and sentence, three or four objects or places with one sentence each, how the camera gets from one to the next, the closing sentence, and the name. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **The scenes.** List each object's parts and what they are made of. Build each one in Blender. Start from the closest scene in `kit/`.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one, and give me the render time: time one lifelike frame of each scene and multiply.
4. **Stills.** For each scene, one drawn still and one lifelike still from the same camera.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Preview.** Render every scene small (30% size, every ninth frame) and check the moves.
7. **Render** the data and the lifelike frames. Lifelike frames are only needed where the film shows them.
8. **Draw** with `draw_all.py`, which turns data frames into drawings as they finish.
9. **Join** with `film.py`, then `assemble.sh` for the loops, stills and music.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do render the drawing and the real version from the same 3D scene and the same camera, so they line up to the pixel.
- Do keep the camera moving through every change.
- Do use one dark ink and one accent per chapter, and carry the accent into the real version.
- Do make the drawings precise: a line on every fold, thin rings on glass, height lines on hills.
- Do give the real version one flaw or surprise: mist, shadow, a reflection.
- Do leave empty paper around the drawing. The words need it.
- Don't cut. Follow something instead: a tile, falling water, a cloud.
- Don't use a straight, hard wipe between drawn and real.
- Don't mix three or four accents in one chapter. Only the tile board gets more.
- Don't fill the frame with words. One short sentence at a time is enough.
- Don't copy the example's objects, words or name. Copy the look.

## Style values

```yaml
style: Duotone Draft
format: 16:9, 24 fps
colour:
  paper: "#FCFDFC"
  chapters:
    lens:   { ink: "#0A5C44", accent: "#F0609E", paper: "#FCFDFC" }
    tiles:  { ink: "#1B2A9E", accents: [blue, pink, green, lilac, amber], paper: "#FDFCF7" }
    wheel:  { ink: "#6A1230", accent: "#5CC8F0", paper: "#FFF1EF" }
    valley: { ink: "#8F3410", accent: "#FFC52E", paper: "#FFFCF8" }
  words: { on-paper: "#101014", on-real: "#FFFFFF", on-mist: "#101014" }
drawing:
  shading: three flat tones, thin slanted lines in the darkest
  lines: every edge between parts, every fold, thicker outline
  extras: rings on glass, height lines on hills, faint 64px grid on the page
type:
  font: Albert Sans        # free, Google Fonts
  sentence: { weight: 600, size: 84-87px at 1080p, 1-2 lines }
  name: { weight: 700, size: 155px at 1080p, once }
moves:
  turn-real: { time: 1.2s, soft slanted front, edge 20% of the frame }
  turn-real-landscape: { time: 1.4s, far to near }
  line-to-solid: { draw: 1.1s, spin: 1s }
  parts-in: { time: 1.2s, 0.07s apart, very fast then very slow }
  dive: { time: 1.1-1.2s, into a tile }
  down-the-page: { time: 1.4s, follow a line in the drawing to the next place }
words: { in: 0.34s each, 0.085s apart, out: 0.22s }
camera: never stops, no hard cuts
pacing: { swap drawn/real every: 2-6s, total: 30-80s }
sound:
  music: { light electronic, soft start, beat enters on the first change }
  sfx: none
  master: { loudness: -15 LUFS, true-peak: -1dB }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/duotone-draft/) again and compare: every move in your video matches its clip there.
- Halfway through each change, the drawn and lifelike halves meet with no jump or double edge.
- There is no hard cut anywhere.
- Drawings have clean lines with no speckle or shimmer when the camera moves.
- Every sentence is easy to read: nothing bright or busy behind it.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
