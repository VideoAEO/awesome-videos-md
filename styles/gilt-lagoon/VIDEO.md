# Gilt Lagoon video style

One gold object on a deep teal stage. Three close-ups tease it first, each with one small white claim. Then it turns in moving light, half of it falling to black, gets its name, comes apart into layers and hangs open. The parts drop back in, the camera climbs to look straight down, and short claims land one by one. Then flat gold shapes open out of the object's centre and frame the next scene. One line on black closes it, with the last words in gold.

## At a glance

| | |
|---|---|
| **Good for** | Launches of hardware, chips, devices and materials, 30 to 60 seconds. Also software you can picture as an object. |
| **Not good for** | Tutorials, screen demos, talking-head videos. |
| **Best audience** | Buyers, press and early users, on a launch page, YouTube, LinkedIn or an event screen. |
| **Pros** | Looks like a big-brand product film with free tools: no image or video model. Few words, so it works in any country. |
| **Cons** | Slow to render: about three hours for 35 seconds on a computer with no graphics card. Everything rests on one object, so it needs real detail. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/gilt-lagoon
```

Then open and look at every image in `styles/gilt-lagoon/reference/` and pull a few frames from `styles/gilt-lagoon/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/gilt-lagoon/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| The object, its parts and the closing scene | **Blender** through its Python module (`pip install bpy`), starting from `kit/` | Required, free |
| Words, gold shapes, logo | **Python** with NumPy, Pillow and skia-python, starting from `kit/film.py` | Required, free |
| The shape of your product | Photos or a 3D file (STEP, STL, OBJ or GLB) you send, rebuilt in brass and gold | A made-up object in the same style (general vibe only) |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have |
| Assembly | ffmpeg, the Open Sans font | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, thought leadership, explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), 4 or more photos of the product from different sides (1600 px wide or more) or a 3D file, and 4 to 6 short claims | Photos of the inside, brand colour |
| Thought leadership | The idea in one sentence and the object that stands for it | A logo |
| Explainer | The one object to explain, and what three of its parts do | A logo, photos of the parts |

**General vibe (no product photos):** thought leadership and an explainer can use a made-up object that stands for the idea. Never show made-up figures as if they were real ones about my product.

**Does not make:** product demo, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up deep-sea sensor called "Fathrel". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (35 s, 16:9, with the style's music) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moments caught mid-move | The target for the moving light, the layers leaving, the shallow focus, the climb, the gold shapes and the word roll |
| `kit/` | The code for every scene | Start from this code. Change the object, the words and the closing scene; keep the light, the camera and the timing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product and my words, not our round sensor and its claims.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 24 frames a second. For 9:16, put the object in the top half and the claims under it.
- **The stage.** One smooth teal gradient, `#7C9E9C` at the top right to `#005462` at the bottom. No floor, no horizon, no props. Turns and the open stack use the darker version.
- **The object.** Brass and gold, with real construction: a body with rounded edges and through-holes, a board, a coil, a cover, clamps, bolts, screws, pins and tiny printing. Turned metal gives the two bright wedges that sweep round as the light moves.
- **Small jewels inside.** Blue board `#1747A6`, blush cover `#C9A09A`, copper coil `#B97A56`, a little green. They only show when the object opens.
- **Light.** One big soft lamp that travels, one thin cool one, one warm one from below. Leave the rest dark, so unlit metal goes black.
- **Close-ups.** Very shallow focus. Only one part is sharp.
- **The gold shapes.** Flat plates in leaf gold `#E9CF86` and blush, some ribbed, each with a thin bright edge and a soft shadow. They are cut from the same shapes as the object's centre.
- **Black** `#000000` for the closing line and the logo, nowhere else.

### On-screen type (set in code)

- **Font:** Open Sans (free, Google Fonts).
- **Claims and name:** Regular, about 46 px at 1080p, white, beside the object.
- **Black line:** SemiBold, about 66 px at 1080p. The last words are Bold with a gold gradient.
- **Logo:** SemiBold, about 78 px at 1080p, once, at the end.

## Motion and pacing

- **Turn:** the lamp travels round the back of the object for about 2.5 seconds, then the object flips in about 0.9 seconds with motion blur. The name fades in as the open face catches the light.
- **Open:** a fast spin, then every layer leaves along one line in about 1.1 seconds, very fast then very slow. After that it keeps drifting. Screws spin out to the sides.
- **Close-ups:** 2 to 3 seconds each, hard cuts, a slow camera drift. The claim comes in 0.25 seconds after the cut.
- **Close:** the cover and glass settle in about a second and the bolts screw down 0.07 seconds apart, while the camera climbs from the side to straight above in about 3 seconds.
- **Stacked lines:** three short lines, one under the other, half a second apart. Then they clear for one longer line.
- **Gold wipe:** the camera dives at the object's centre in 1.3 seconds. Four layers of gold grow out of it, 0.15 to 0.25 seconds apart. The top one has a hole with the next scene already moving inside. The gold is gone about 2 seconds after the push starts.
- **Word roll:** the line slides gently left to stay centred while its ending rolls up every half second. The fourth ending is gold and stays.
- **Words only fade:** in over 0.4 seconds, out over 0.3.
- **Pacing:** shots of 2 to 5 seconds, 30 to 60 seconds in all.

## Sound

Music only. There are no sound effects, and the quiet turns are part of the look.

- **Music:** a slow, wide score that builds. Use `sounds/music.ogg` unless I ask for a new one. Its strong beats fall every two seconds, so land the layers leaving, the cuts and the gold window on them.
- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. With a voice, keep the music about 14 dB quieter than it.
- **Mix:** about -16 LUFS, true peak -1.5 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: three claims for the close-ups (one line each), a short greeting and the name, three short stacked lines, one longer line, the closing scene, the black line with four endings, and the logo. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **The object.** List its parts from bottom to top and what each is made of. Build it in Blender from `kit/puck.py` and render it from the front, the back, the side and one close-up.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one, and give me the render time: time one frame of each shot and multiply.
4. **Stills.** One full-size still per shot. If the metal looks flat or beige, fix the light first: fewer lamps, more black.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Preview.** Render every shot small (30% size, every ninth frame) and check the moves.
7. **Render** each shot with `shots.py` and the closing scene with `ocean.py`, or your own scene in its place.
8. **Words and gold.** Run `film.py` over the frames.
9. **Join** with `assemble.py`.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do move the lamp, not only the object. Light sliding over metal is what makes it look expensive.
- Do let parts of the object go completely black during a turn.
- Do keep one object for the whole film, and show it close up, whole, open and whole again.
- Do keep the claims small and few: one per shot, five words or so.
- Do put real detail inside: screws, pins, tiny printing. The close-ups need it.
- Do cut or land the big moves on the music's strong beats.
- Don't put big headlines over the object.
- Don't light everything evenly. Flat light turns gold into beige.
- Don't animate the words. They fade, and that is all.
- Don't add whooshes to every turn. The quiet is part of the look.
- Don't copy the example's round sensor, words or name. Copy the look.

## Style values

```yaml
style: Gilt Lagoon
format: 16:9, 24 fps
colour:
  stage: { top-right: "#7C9E9C", middle: "#3F7C80", bottom: "#005462" }
  stage-dark: { top-right: "#48787A", middle: "#2A585A", bottom: "#002C38" }   # turns and the open stack
  brass: "#B99C6B"
  leaf-gold: "#E9CF86"
  inside: { board: "#1747A6", blush: "#C9A09A", copper: "#B97A56" }
  black: "#000000"        # closing line and logo only
type:
  font: Open Sans         # free, Google Fonts
  claim: { weight: 400, size: 46px at 1080p, white, beside the object }
  black-line: { weight: 600, size: 66px at 1080p, last words 700 in a gold gradient }
  logo: { weight: 600, size: 78px at 1080p, once }
camera:
  lens: 85mm on the stage, 95-128mm in close-ups with very shallow focus
  climb: 3s from the side to straight above, ease in-out
light:
  key: one soft lamp that travels round the object while it turns
  rule: parts of the object go fully black
moves:
  flip: { time: 0.9s, motion blur }
  open: { time: 1.1s, very fast then very slow, then a slow drift }
  close: { parts drop: 1s, bolts 0.07s apart }
  gold-wipe: { push: 1.3s, four layers, next scene inside the top one, clear by 2s }
  roll: { step: 0.5s, four endings, last one gold }
claim: { in: 0.4s, out: 0.3s, stacked lines 0.5s apart }
pacing: { shots: 2-5s, total: 30-60s }
sound:
  music: { slow build, about 80-120 bpm }
  sfx: none
  master: { loudness: -16 LUFS, true-peak: -1.5dB }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/gilt-lagoon/) again and compare: every move in your video matches its clip there.
- The metal goes from bright to black during a turn. It never looks evenly lit.
- No part cuts through another when the object opens or closes.
- Every claim is easy to read: nothing bright or busy behind it.
- The stage gradient is smooth, with no visible bands.
- The object in the square-on shot and at the start of the gold wipe is in exactly the same place.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
