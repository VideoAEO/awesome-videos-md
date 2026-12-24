# Pixel Porthole video style

A small metal product floats on a flat, very pale grey page. The camera swings in close, brakes hard and drifts over blasted aluminium, a knurled dial and a woven mesh. A round black window of chunky white pixels comes alive with small pictures, beside one square orange light. Tiny typewriter captions type into the empty corner. Once, the page goes black and the part inside comes together piece by piece until its gold disc glows. A dial turns the lights back up, every finish flips into a line, and the name appears in dots.

## At a glance

| | |
|---|---|
| **Good for** | Launches and teasers for a gadget, tool or any small product people can hold, 20 to 50 seconds. |
| **Not good for** | Tutorials, talking-head videos, software with no object to show. |
| **Best audience** | Buyers and press, on a product page, YouTube, X or a shop screen. |
| **Pros** | Looks like a studio product film with free tools: no camera, no image or video model. Few words, so it works in any market. |
| **Cons** | Slow to render: over two hours for 25 seconds on a computer with no graphics card. The product has to be modelled in 3D first. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/pixel-porthole
```

Then open and look at every image in `styles/pixel-porthole/reference/` and pull a few frames from `styles/pixel-porthole/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/pixel-porthole/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page for the moves. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full script from my content, as short on-screen captions (add a spoken script only if I asked for a voice) and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with on-screen words, music and the voice if I asked for one, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6**: it models the product and lights it, and this style depends on that) | Required |
| The product and every shot of it | **Blender** through its Python module (`pip install bpy`), starting from `kit/` | Required, free |
| Captions, pixel pictures, light bloom, end card | **Python** with NumPy and Pillow, starting from `kit/` | Required, free |
| Your product | A 3D file (GLB, OBJ, STEP), or photos from the front, back and sides | A made-up product in the same style (general vibe only) |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have |
| Assembly | ffmpeg; the Cutive Mono, Doto and Besley fonts | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), the product as a 3D file or 5 or more sharp photos (front, back, both sides, top, 2000 px wide or more), its real size, and three to five short things to say | The finishes it comes in, a cut-away or parts photo for the black scene |
| Social short | Product name, 5 or more sharp photos or a 3D file, one thing to say | A logo |

**General vibe (no product files):** a social short can use a made-up product. Never present a made-up product, part or feature as if it were mine.

**Does not make:** product demo of software, tutorial, testimonial, talking head. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up pocket sound recorder called "Chirruck". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (25 s, 16:9, with the music) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six frames caught mid-move | The target for motion blur, the parts on black, the page half lit, and the edge-on turn |
| `kit/` | The code for the product, the shots, the captions and the join | Start from this code. Swap the product; keep the light, the camera timing and the captions |

Where a key frame and `examples/preview.mp4` differ, go by the video.

Copy the look, not the content: use my product, my words and my pixel pictures, not our recorder and bird.

## Look

- **Frame.** The size I chose in stage 1. The kit is set to 1280x720 at 25 frames a second. For another size, change three things: the resolution in `reset()` in `kit/recorder.py`, the `1280` and `720` in `proj()` in `kit/shots.py`, and the size and caption positions in `kit/comp.py` (multiply every position and font size by 1.5 for 1920x1080). For 9:16, stand the product upright and put captions above and below it.
- **Page.** Flat `#F3F3F3`. No gradient, no floor, no shadow: the product floats. The end card alone is lighter, `#FDFDFD`.
- **Product.** Cool silver metal with a fine blasted grain, soft wide reflections and a dark band along the edge that turns away. Rounded corners with a thin bright bevel. Small real details carry the close-ups: screws, holes, knurling, mesh.
- **The window.** A round black disc with a 17 by 17 grid of square pixels, each with a small gap and slightly soft corners. Unlit pixels are just visible. Lit ones are pure white with a small glow. Pictures are simple: a meter, an animal, a moon.
- **The light.** One small square, `#FF7319`, blinking. It is dark red when off. It is the only strong colour on the pale page.
- **The black stage.** Pure black `#000000`, thin bright edges on metal and glass, and one gold part that lights up.
- **Finishes.** Silver in the middle, with one soft and one dark colour either side.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Captions:** Cutive Mono (free, Google Fonts), about 39 px at 1080p, ink `#1A1A1C` on the page, near-white on black. Two to six words. Tiny on purpose.
- **Name:** Doto Black with round dots, or dots placed one by one as in `kit/comp.py`, about 100 px at 1080p, once.
- **Closing line:** Besley Regular, about 70 px at 1080p, one short sentence.
- **Web address:** Cutive Mono, about 39 px at 1080p, typed under the name.

## Motion and pacing

- **Arrive, brake, drift.** Every shot starts moving fast, settles within about 0.7 seconds, then drifts slowly until the cut. Use real motion blur on the fast part.
- **Close-ups:** 0.8 to 1.8 seconds each. Whip out (flick the camera sideways) in the last 0.14 seconds. Something always moves: a dial turns, a key goes down.
- **Pixels:** step about 12 times a second. One picture becomes the next in a single frame. No fades.
- **Captions:** 20 to 26 letters a second, no cursor. The line's final width sets its place, so nothing shifts while it types. They leave with the cut.
- **The black stage:** parts slide through along one line for 2 seconds while the gaps close, the finished piece turns to face us in 1 second, and the gold disc lights up in 0.75 seconds.
- **Dial to light:** the dial turns for 1.75 seconds. The page goes from black to pale grey and the lights rise with it.
- **Edge-on:** the product tips to its thinnest side in 1.35 seconds, mostly in the first half. Half a line sits above, half below, and both close in.
- **Line-up:** each finish rises from below and tips to face us in 0.95 seconds, 0.3 seconds apart.
- **End card:** the closing line alone for about 1.3 seconds, then a hard cut. A ring of pale dots spreads from the middle and leaves the name behind in about half a second, and the web address types in under it. Hold it for a second or more.
- **Pacing:** 1 to 3 seconds a shot on the page, 3 to 4 for the dark scenes, 20 to 50 seconds in all. Put the cuts on the beat.

## Sound

- **Music:** a dry, light electronic beat at about 116 to 120 beats a minute. Use `sounds/music.ogg` unless I ask for a new one.
- **Sound effects:** none in our example. If I ask for them, use short soft swishes on the fast camera moves only, from real recordings.
- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. With a voice, keep the music about 14 dB quieter than it.
- **Mix:** about -14 LUFS, true peak -1.5 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as captions only: one line for the pixel window, one for the close-ups, one for the part inside, a pair for the light, a pair for the thin side, one for the finishes, the closing line, the name and the web address. Two to six words each. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Model the product.** Import my 3D file, or model it from my photos in the way `kit/recorder.py` does. Show me one straight-on still and one angled still beside my photos, and fix the shape before going on.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one, and give me the render time: time one frame of each shot and multiply.
4. **Stills.** Render one still per shot at full size with its caption in place.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Test the moves.** Render three frames of each shot (start, middle, end) at low quality. Check that the pixels change, the captions sit on empty page and nothing important leaves the frame.
7. **Render** each shot with `kit/shots.py`, on a transparent background.
8. **Compose** with `kit/comp.py`: page, glow, captions, end card.
9. **Join** with `kit/assemble.py`, cuts on the beat, music under it, and the voice if there is one.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do keep the page empty: one product and one caption at a time.
- Do let the camera arrive fast, brake hard and then drift.
- Do keep captions tiny, in the emptiest corner.
- Do move something inside every close-up.
- Do step the pixel pictures.
- Do save the black stage for the one part people never get to see.
- Don't add a floor or a shadow.
- Don't use a second bright colour. Orange belongs to the light.
- Don't set captions large or bold.
- Don't fade between shots. Cut, or whip and cut.
- Don't copy the example's recorder, bird, words or name. Copy the look.

## Style values

```yaml
style: Pixel Porthole
format: 16:9, 25 fps
colour:
  page: "#F3F3F3"
  end-card: "#FDFDFD"
  silver: "#A8B1B9"
  steel-shadow: "#3C4045"
  window-black: "#0E0E10"
  stage-black: "#000000"
  pixel: "#FFFFFF"
  lamp: "#FF7319"          # one small light, dark red when off
  gold: "#E9A53C"          # one glowing part, on black only
  ink: "#1A1A1C"
type:                      # all free, Google Fonts
  caption: { font: Cutive Mono, size: 39px at 1080p, typed: 20 to 26 letters a second }
  name: { dots drawn one by one (or Doto 900 round), size: 100px at 1080p, once }
  closing-line: { font: Besley 400, size: 70px at 1080p }
  web-address: { font: Cutive Mono, size: 39px at 1080p, typed under the name }
product:
  finish: blasted aluminium, metallic, roughness 0.34, fine bump grain
  light: bright white room, a dark lower half for near-black sides, no floor, no shadow
  window: { grid: 17x17 square pixels, steps: 12 a second, no fades }
camera:
  arrive: 0.7s, ease-out (quint), then a slow drift
  whip-out: 0.14s
  focus: shallow on close-ups, deep on whole-product shots
moves:
  close-ups: 0.8-1.8s each, cut on the beat
  black-stage: { slide: 2s, turn: 1s, glow: 0.75s }
  dial-to-light: 1.75s, page and lights rise together
  edge-on: { turn: 1.35s, two caption halves close in }
  line-up: { stagger: 0.3s, each: 0.95s }
pacing: { shots: 1-3s, dark scenes: 3-4s, total: 20-50s }
sound:
  music: { dry electronic beat, about 116-120 bpm }
  sfx: none in our example (short swishes optional)
  master: { loudness: -14 LUFS, true-peak: -1.5dB or lower }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/pixel-porthole/) again and compare: every move in your video matches its clip there.
- The product matches my photos: shape, buttons, ports, colours and proportions.
- The page is one flat grey in every pale shot, with no edge or tint around the product.
- The pixel pictures change through the shot and never fade.
- No caption touches the product or changes place while it types.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every claim about my product came from me.
- The final file plays from start to end with sound.
