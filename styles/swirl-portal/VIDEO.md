# Swirl Portal video style

Bright picture tiles, icons and a sound clip swirl round a few short words on white. They rush to the middle, fuse, and a wobbly glass window grows there with a full 3D scene inside. It opens. Then that one scene, with the camera locked, is remade on the beat: snow, paper, neon, clay, ink. A drawn line becomes a flight path. A sentence ends in a rolling picture. One object changes material while the camera moves round it. Round things from different worlds flash past behind a name that never moves, and a smear of the tile colours leaves the last line on black.

## At a glance

| | |
|---|---|
| **Good for** | Launches of creative tools, AI features, editors and templates, 30 to 60 seconds. Anything that turns one thing into many. |
| **Not good for** | Step by step tutorials, screen demos, talking-head videos. |
| **Best audience** | New users and press, on a launch page, YouTube, LinkedIn or X. |
| **Pros** | Fast, colourful and full of surprises, with free tools: no image or video model. Very few words, so it works in any country. |
| **Cons** | Every look is its own 3D render, so it takes a few hours on a computer with no graphics card. It needs strong, simple scenes. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/swirl-portal
```

Then open and look at every image in `styles/swirl-portal/reference/` and pull a few frames from `styles/swirl-portal/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/swirl-portal/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| The scenes, looks and materials | **Blender** through its Python module (`pip install bpy`), starting from `kit/` | Required, free |
| Tiles, words, drum, drawn line, name | One web page filmed frame by frame in **Chrome** (`kit/film.html`, `kit/shoot.py`) | Required, free |
| Glass window and ink drawing | **Python** with NumPy, SciPy, OpenCV and Pillow (`kit/lens.py`, `kit/ink.py`) | Required, free |
| Pictures in the tiles | Your own photos, screenshots or clips | Stills from the 3D scenes |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have |
| Assembly | ffmpeg, the Figtree font | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, thought leadership, explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, one scene or object that shows what it does, 4 to 6 looks for it, and 3 short lines | A logo (SVG, or PNG 1000 px wide or more), 5 to 9 pictures for the tiles (1000 px wide or more), brand colours for the tiles |
| Thought leadership | The idea in one sentence and the scene that stands for it | Pictures for the tiles |
| Explainer | The one thing to explain, and 4 to 6 versions of it | A logo, pictures for the tiles |

**General vibe (no product photos):** thought leadership and an explainer can use any simple scene that stands for the idea. Never show a made-up result as if my product had made it.

**Does not make:** product demo, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up tool called "Ostrelle". All of it was made from scratch.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (30 s, 16:9, with the style's music) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moments caught mid-move | The target for the ring, the fuse, the glass rim, the word roll, the flight and the smear |
| `kit/` | The code for every scene | Start from this code. Change the scenes, the pictures and the words; keep the timing, the easing and the type |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my scene and my words, not our lighthouse, paper plane or armchair.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, make the ring tall and keep the words on two lines.
- **White stage** `#FDFDFD`. No floor, no texture. Near black type `#0B0B0D`.
- **Tiles.** A mix, at 1280 wide: two pictures (262 by 278 and 318 by 180 px), a prompt card (160 by 208, violet to orchid), a sound clip (268 by 80, marigold with a dark wave) and five square icon chips of about 60 px in teal, coral, marigold, violet and blue. Round corners, a soft shadow, no outline.
- **Glass window.** A rounded rectangle with a wobbly rim. The rim bends and flips the picture near the edge, with a thin light line, slight colour fringes and a soft shadow on the white.
- **Scenes.** Lifelike 3D, warm low light, one clear shape against a simple background. Leave a dark or calm band low in the frame for the words.
- **Looks.** Rebuild the scene in another material, not a colour filter: snow and broken ice, layered cut paper, neon tubes in the dark, thumb-marked clay, pen and ink on cream paper.
- **Materials.** Same object, same room: velvet, corrugated cardboard, balloon foil, painted china, mirror tiles.
- **Round pictures.** Six round things seen from straight above, all sharing one centre. Some fill the frame, some sit on a plain ground, and a lens then closes to black.

### On-screen type (set in code)

- **Font:** Figtree (free, Google Fonts), slightly tight.
- **Lines on white:** Medium, 130 to 156 px at 1080p, near black, in the clear middle of the ring.
- **Lines on pictures:** Medium, about 117 px at 1080p, white with a soft shadow.
- **Name:** SemiBold, about 252 px at 1080p, white, centred, dead still.
- **Last line:** Medium, about 111 px at 1080p, white on black.

## Motion and pacing

- **Swirl:** the ring turns about 175 degrees in just over a second, slow, fast, slow, then drifts at 13 degrees a second. Swap the words and some of the pictures during the spin. Blur what is fast or far away.
- **Fuse:** every tile rushes to the middle in about 0.7 seconds, shrinking and blurring.
- **Window:** a blurred bead of glass grows to two thirds of the frame and sharpens in about a second, rests for a few frames, then fills the screen in half a second.
- **New looks:** a hard cut every 0.9 seconds with the camera locked and one slow push in running through all of them. The word starts 0.1 seconds before the cut and rolls up in 0.35.
- **Hand-made looks** (paper, clay, ink) move at ten poses a second.
- **Path:** draw the line in 1.1 seconds, cut, and fly the same line on the screen for about 2 seconds.
- **Drum:** seven tiles roll through the end of the sentence, very fast then slow, in 1.3 seconds. The last one opens to full frame in 0.4.
- **Materials:** one unbroken camera curve for 4.5 seconds, a hard cut every 0.9.
- **One centre:** three round pictures at 0.6 seconds, then 0.3, 0.17 and 0.13, then a lens that shuts on black in 1.4 seconds. The name never moves; a soft patch of blur wanders through its letters.
- **Smear:** the name wipes away right to left through the tile colours in 0.6 seconds and leaves the last line.
- **Pacing:** 30 to 60 seconds in all. White parts are calm, scene parts cut fast.

## Sound

Music only. There are no sound effects.

- **Music:** bright and funky with a clear beat. Use `sounds/music.ogg` unless I ask for a new one. It runs at exactly 100 beats a minute, so at 30 frames a second a beat is 18 frames. Put every cut on a beat or halfway between two. Only the last quick flash of round pictures may be faster.
- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. With a voice, keep the music about 14 dB quieter than it.
- **Mix:** about -16 LUFS, true peak -1.5 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: two short lines for the ring, "Now in" plus one word per look, two halves of a line for the path, a sentence that ends in a picture, the list of materials, the name, and the last line. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **The scenes.** Pick one scene for the looks, one path scene, one object for the materials and six round things. Each must read in half a second.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one, and give me the render time: time one frame of each look and multiply.
4. **Stills.** One full-size still per look and per material. If two neighbours look alike, change one.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Preview.** Render every scene small (30% size, every ninth frame) and check the moves with the words on top.
7. **Render** the 3D scenes, then make the ink frames.
8. **Tile pictures.** Fill the tiles and the drum from the finished frames or my own pictures (`imgs.py`).
9. **Film** the page with `shoot.py`, add the glass window with `lens.py`, and join with `assemble.py`.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do keep the words in the clear middle and let the tiles pass round them.
- Do lock the camera when you change the look. The viewer should see that it is the same scene.
- Do make neighbouring looks very different: snow, then paper, then neon.
- Do start the new word just before the cut, so the ear and eye land together.
- Do line up the centres of the round pictures exactly, or the fast part falls apart.
- Do use real pictures from your own work in the tiles.
- Don't put boxes or bars behind the words.
- Don't let the tiles move at one steady speed. They spin, then drift.
- Don't change the scene and the look at the same time.
- Don't add whooshes to every cut. The music does that job.
- Don't move the name at the end. Only the pictures change.
- Don't copy the example's scenes, words or name. Copy the look.

## Style values

```yaml
style: Swirl Portal
format: 16:9, 30 fps
colour:
  stage: "#FDFDFD"
  ink: "#0B0B0D"
  tiles: { picture: "#12B5A6", voice: "#2B7BFF", sound: "#FFC02E", text: "#6E56F8", video: "#FF5A4F" }
  prompt-card: { from: "#5B45F0", to: "#D15CF5" }
  black: "#000000"        # name and last line only
type:
  font: Figtree           # free, Google Fonts
  lines-on-white: { weight: 500, size: 130-156px at 1080p, spacing: -0.032em }
  lines-on-pictures: { weight: 500, size: 117px at 1080p, white, soft shadow }
  name: { weight: 600, size: 252px at 1080p, spacing: -0.045em }
tiles:
  mix: 2 pictures, 1 prompt card, 1 sound clip, 5 icons
  corner: about 23% of the short side
  ring: about 80% of the frame wide, 73% high
moves:
  swirl: { spin: 175 degrees in 1.05s, ease in-out, then drift 13 degrees a second }
  fuse: { time: 0.7s, accelerating, blur up to 9px }
  window: { grow and sharpen: 1s, rest: 0.1s, fill the frame: 0.5s, rim wobble fades }
  look-change: { every: 0.9s, hard cut, word starts 0.1s early and rolls in 0.35s }
  hand-made looks: 10 poses a second
  path: { draw: 1.1s, cut, fly: 2.1s along the same line }
  drum: { seven tiles in 1.3s, very fast then slow, last tile opens in 0.4s }
  materials: { every: 0.9s, one camera move of 4.5s }
  one-centre: { 0.6s x3, then 0.3s, 0.17s, 0.13s, lens shuts in 1.4s }
  smear: { time: 0.6s, right to left, tile colours }
pacing: { white parts: 1.5-4.5s, cuts: 0.9s, total: 30-60s }
sound:
  music: { bright, clear beat, about 95-105 bpm, cuts on the beat or half beat, except the last quick flash }
  sfx: none
  master: { loudness: -16 LUFS, true-peak: -1.5dB }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/swirl-portal/) again and compare: every move in your video matches its clip there.
- No tile ever covers a word in the ring.
- When the look changes, the camera and the layout hold: flick between the two frames and the main shape stays in place.
- Every cut lands on a beat or halfway between two, except the last quick flash.
- The flying object follows the same line that was drawn.
- The round pictures share one centre and the name never shifts.
- Every word is easy to read on every look.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
