# Cloud Dive video style

A lifelike 3D product film with almost no words. It opens on a bright sky above the clouds, drops into one, and the white fades into the softer clouds printed on the product. The product floats and turns in clean daylight, then come close-ups that each do one thing: a light slides along a metal edge, the shell turns clear and the cells inside light up, a dial clicks round, and water hits at full speed. It ends hanging over a bank of cloud with its name underneath.

## At a glance

| | |
|---|---|
| **Good for** | Launches and product pages for things you can hold: gadgets, bottles, tools, cosmetics, packaging. 15 to 40 seconds. |
| **Not good for** | Software, tutorials, talking-head videos, anything that needs a lot of explaining. |
| **Best audience** | Shoppers and press, on a product page, a launch post, YouTube, Instagram or a shop screen. |
| **Pros** | Looks like a big-brand product film with free tools: no image or video model, no photos of clouds, no studio. |
| **Cons** | Slow to render: about three hours for 22 seconds on a computer with no graphics card. Needs a 3D model, or a product simple enough to model from photos. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/cloud-dive
```

Then open and look at every image in `styles/cloud-dive/reference/` and pull a few frames from `styles/cloud-dive/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/cloud-dive/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full shot list (this style has no voice unless I ask for one) from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the shots, the closing words, the music and the splash (and a voice only if I want one), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6**: it writes the 3D scenes, and this style depends on them) | Required |
| The product, the water and the cells | **Blender** through its Python module (`pip install bpy`), starting from `kit/product.py` | Required, free |
| Sky, clouds, joining the shots, the name | **Python** with NumPy, Numba and Pillow, starting from `kit/sky.py` and `kit/film.py` | Required, free |
| The product's shape | A 3D file from me (GLB, OBJ or FBX) | Model it in Blender from 4 to 6 photos |
| Sound effect | One real splash in `sounds/`. Included, free to use | Already included |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`) | No voice, record the script yourself, or use any text-to-speech you have |
| Assembly | ffmpeg, the Sora font | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), and either a 3D file of the product or 4 to 6 photos of it from every side on a plain background (2000 px or more) | Two or three real features to show close up, brand colour |
| Social short | The same, plus the one feature to show | A closing line |

**General vibe (no assets):** both types can use a made-up product, as our example does. Never show my real product doing something it can't: no water shot unless I say it is waterproof, no made-up parts inside it.

**Does not make:** product demo of software, explainer, thought leadership, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up speaker called "Cirravel". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (22 s, 16:9, with the style's music and splash) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moments caught halfway | The target for the drop into cloud, the fade onto the glass, the turn, the water, the shell clearing and the cells filling |
| `kit/` | The code for every shot | Start from this code. Change the product, its parts and the words; keep the light, the sky and the timing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product and my words, not our speaker.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, move the camera back and keep the product in the middle.
- **One sky everywhere.** The same clear day is behind the product, printed on it or reflected in it, and in its metal.
- **The opening sky** is real 3D cloud, not a photo: tall white cumulus with grey-blue shadows, deep blue above, pale haze at the horizon.
- **Light.** One very large soft light from the upper left, two tall cool strips that draw the edges, a pale blue sky all round. No hard shadows, nothing black except tiny details.
- **Materials.** Satin glass with a clear coat, fine-grained silver-blue metal, polished rims. Every edge is rounded and catches a thin line of light.
- **Background.** Pale sky from `#8FC0EE` to `#E3EEF9` with soft, out-of-focus clouds drifting slowly.
- **The water shot** is the one loud moment: a white glow behind the product, storm blue `#3A6DB5` in the corners, thin rain streaks, motion blur.
- **The see-through shot:** clear shell, dark cells that fill with small bright blue squares, one warm copper part.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Sora SemiBold (free, Google Fonts).
- **On the product:** the name in dark metal letters, about a quarter of the product's width.
- **At the end:** the name, about 111 px at 1080p, ink `#13294A` on white cloud, with one line of four or five words under it at about 38 px. No captions anywhere else.

## Motion and pacing

- **Dive:** about 1.3 seconds of calm level flight, then the camera tips down and drops into a cloud, slow then fast, until cloud closes in and the frame is white. It fades over 0.4 seconds into the clouds on the product, very close, and the camera pulls back and turns upright, fast at first, settling over two seconds.
- **Turn:** straight on from the landing with no cut, front to back in about 1.7 seconds, slow, fast, slow, with a small tilt that never stops.
- **Close-up:** the camera slides round one part and slows down while the part does one small thing. Our dial turns in six quick steps, one every 0.28 seconds, and small lights follow it.
- **Water:** cut in on a white flash that fades in 0.2 seconds. The product rushes in and brakes in half a second. Drops and ribbons run across it at different speeds. It shoots out of frame in a quarter of a second.
- **Inside:** a line of light travels up in 0.4 seconds and leaves clear glass behind it. The cells fill one after another, 0.24 seconds apart, 0.6 seconds each.
- **Edge:** a slow slide along a corner while one long highlight moves over the metal.
- **Close:** the product comes down from above, slowing over 2.6 seconds, over a bank of cloud. The name fades up at 1 second, the line 0.4 seconds later. Fade to white, then the logo.
- **Never** let the product stand completely still.
- **Pacing:** two to three seconds a shot, cuts on the beat, 15 to 40 seconds in all.

## Sound

Music does the work. One real sound, the splash, lands on the water shot.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. With a voice, keep the music about 14 dB quieter than it.
- **Music:** bright electronic, 135 to 140 beats a minute, calm for the sky, then a lift. Use `sounds/music.ogg` unless I ask for a new one. Its lift comes 2.85 seconds in: put the landing there, and cut on its beat (0.4375 seconds).
- **Sound effects:** `sounds/splash.ogg`, once, on the water cut. Dip the music a little under it. Do not add clicks or whooshes.
- **Mix:** about -14 LUFS, true peak -1.5 dB or lower. The levels used are in `kit/assemble.py`.

## Build steps

**For the script (stage 2):**

1. **Script.** There is almost no text, so write a shot list instead: the opening sky, the turn, two or three close-ups (which part, and the one thing it does), the fast shot, what is inside, and the closing line. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Model** the product, or load my 3D file, with real materials and rounded edges. Show me a front, side and back still and wait until I say it looks right.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one, and give me the render time: time one frame of each shot and multiply.
4. **Stills.** Render one still per shot at full size. Each must pass for a real product photo before you go on. If it does not, fix the light and the materials first.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Preview** every shot small (a quarter size, every eighth frame) and check the framing from start to end.
7. **Render** each shot with the kit (see `kit/README.md`).
8. **Join and mix** with `film.py` and `assemble.py`, with the cuts on the beat.
9. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do give the sky two and a half to three seconds before showing the product. The wait makes the landing work.
- Do put the same sky behind the product, on it and in its reflections.
- Do give every close-up one small action: a dial turns, a light slides, a cell fills.
- Do keep the light soft and the shadows pale. Nothing on screen should be black except tiny details.
- Do use one loud, fast shot, such as the water, among the calm ones, best near the end.
- Do cut on the beat, and start the first big beat as the camera lands.
- Don't cover the shots with captions. The name at the end is enough.
- Don't let the product stand still. A slow drift is enough.
- Don't use strong or warm colours, except one tiny part inside. More would break the clear-day look.
- Don't use a flat photo of the product and only slide it. This style needs real 3D.
- Don't copy the example's speaker, name or closing line. Copy the look.

## Style values

```yaml
style: Cloud Dive
format: 16:9, 30 fps
colour:
  sky: { top: "#4F90E4", low: "#CFE1F5" }
  print: "#8FC0EE"          # the sky on the product
  cloud: "#F4F8FC"
  metal: "#A9BBD6"
  storm: "#3A6DB5"          # the water shot only
  light: "#2E8BFF"          # small lights only
  marker: "#7FEBFD"         # the dial's marker and dots
  ink: "#13294A"
type:
  font: Sora                # free, Google Fonts
  name: { weight: 600, size: 111px at 1080p, once, at the end }
  line: { weight: 600, size: 38px at 1080p, 4-5 words }
light: { key: large and soft from upper left, edges: two cool strips, shadows: pale blue }
motion:
  dive: { drift: 1.3s, drop: 1.6s, cloud to product: 0.4s fade, pull-back: 2.4s ease-out }
  turn: { front to back: 1.7s, ease in-out }
  dial: { steps: 6, every: 0.28s }
  water: { flash: 0.2s, brake: 0.5s, exit: 0.25s, motion blur: on }
  cells: { shell clears: 0.4s, each cell: 0.6s, stagger: 0.24s }
  close: { settle: 2.6s, name at: 1.0s, line at: 1.4s, white: 0.55s }
pacing: { scenes: 2-3s, opening sky: 3s, total: 15-40s, cuts: on the beat }
sound:
  music: { 135-140 bpm, bright, lifts as the camera lands }
  sfx: [one real water splash]
  master: { loudness: -14 LUFS, true-peak: -1.5dB }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/cloud-dive/) again and compare: every move in your video matches its clip there.
- The landing falls on the music's lift, and every cut is on a beat.
- The fade from cloud to product is smooth: step through it frame by frame.
- No shot flickers or shows grain in the glass or the metal.
- Nothing on the product is wrong: the shape, the parts, the name and what it can do.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
