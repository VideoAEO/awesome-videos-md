# Ribbon Mist video style

A product film with almost no words. Loose teal dust rolls through a black frame and settles into ribbons that trace the product. Then the real thing is revealed in the dark, part by part: a lamp switches on and the room glows red, a glowing outline turns into a window, three close-ups pass, then a shoulder catches a line of light and the whole room fills with pale mint. A dial becomes a wheel, and the product bursts out onto a black track under a pale misty sky with teal streaks rushing past. The camera tilts down from the sky to the name, then a small mark lights on black.

## At a glance

| | |
|---|---|
| **Good for** | Hardware and design launches, 40 to 90 seconds, where the shape of the product is the story. |
| **Not good for** | Software, tutorials, talking heads, anything that needs explaining in words. |
| **Best audience** | Buyers, press and fans, on a launch page, YouTube or an event screen. |
| **Pros** | Looks like a car-brand film with free tools: no image or video model. Works in any language, because it has almost no words. |
| **Cons** | Needs a good 3D shape of the product. Slow to render: about an hour and 45 minutes for 42 seconds on a computer with no graphics card. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/ribbon-mist
```

Then open and look at every image in `styles/ribbon-mist/reference/` and pull a few frames from `styles/ribbon-mist/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/ribbon-mist/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6**: it writes the 3D scenes, and this style depends on them) | Required |
| The product, the dark rooms and the track | **Blender** through its Python module (`pip install bpy`), starting from `kit/` | Required, free |
| Light ribbons, dial, name, mark, glow and grain | **Python** with NumPy, SciPy, scikit-image, Numba, OpenCV, Pillow and OpenEXR, starting from `kit/` | Required, free |
| The product's shape | A 3D file you send (GLB, OBJ, FBX, STEP or .blend) | A simpler model Claude makes from clear photos: front, side, back, top |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have |
| Assembly | ffmpeg, the Michroma and Inter fonts | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), and the product's shape: a 3D file, or at least 4 clear photos (front, side, back, top, 1600 px wide or more) | Close-up photos of 3 details, one true number for the dial, brand colour |

**General vibe (no assets):** only if I ask for a made-up product. Then invent a name and a shape, as our example does. Never show a made-up number as if it were a real one about my product.

**Does not make:** product demo of software, explainer, thought leadership, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up car called the "Ostrel L1". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (42 s, 16:9, with the music) | Watch it first, start to end. Pull a frame every half second through each move |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moves caught halfway | The target for the dust gathering, the lamp drawing on, the light coming up, the outline, the dial and the tilt |
| `kit/` | The code for every scene | Start from this code. Swap the car for my product; keep the light, the timing and the camera moves |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product, my name and my details, not our car.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 24 frames a second. For 9:16, turn long products to a steeper angle and keep the name above them.
- **One main light colour per scene.** Teal draws the shape, red fills one scene, pale mint fills the lit room and the track. Never two at once, apart from red tail lights (or one small red light on the product).
- **Ribbons.** Thin lines that follow the length of the product, about 35 of them, with fine dust around them. Lines facing the camera are bright, lines behind are faint. No solid surface.
- **Dark rooms.** Near-black `#05090B`. One big soft light above and one long thin light at the side, so each curve carries one clean highlight.
- **The product.** Satin silver with a slight mint tint `#C9D8D6`, dark glass, black lower parts. If my product has its own colour, keep it, but keep the finish satin.
- **The lit room.** A pale glow behind the product that fades upwards, a dark floor that melts into the glow. No visible walls.
- **The track.** Black ground, pale misty sky, a soft sun, teal bands that run with the movement. No trees, buildings or signs. If my product does not drive, use the place where it does its job, kept just as empty.
- **Details.** Three close-ups of parts only this product has. Thin slice in focus.
- **Glow and grain.** A soft glow round every light, light vignette, fine grain.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Name:** Michroma (free, Google Fonts), about 66 px at 1080p, letter spacing 0.3 em, dark teal `#1A3A42` on the pale sky. Once.
- **Line under it:** Inter Medium (free, Google Fonts), about 22 px at 1080p, capitals, wide spacing.
- **Dial number:** Michroma, about 87 px at 1080p, white, counts up. The unit sits under it in Inter.
- **Nothing else.** No captions.

## Motion and pacing

- **Camera rule:** every shot starts close, pulls back with a slow start, a fast middle and a slow end, then creeps for about a second.
- **Dust to ribbons:** dust drifts for 1.5 seconds, settles from nose to tail in about 2.5 seconds while the camera backs away, flows for a second, then one bright pulse runs through and the frame goes black.
- **Lamp:** the strip draws itself in about a third of a second with one flicker. The camera pulls from macro to the full front in about 3 seconds. Red comes up during the pull, over about 1.6 seconds.
- **Unveil:** one line of light for 1.2 seconds, then black to pale mint in 1.5 seconds during a 3 second pull back. A rear light draws out from its centre as the camera stops.
- **Details:** three shots of 1.2 to 1.4 seconds. One thing happens in each: a light slides past, a ring lights up, a line draws on.
- **Outline:** a teal line draws round a window or opening in 1.1 seconds, the product fades up in 1.5 seconds, and the camera rises and turns to a view from above in about 2.5 seconds.
- **Match cut:** a dial fills in 1.15 seconds, then fades into a round part of the product in a third of a second. Same centre, same radius, to the pixel.
- **Track:** three shots of about 3 seconds: side, behind, front. Moving parts blur, streaks run past.
- **Tilt to the name:** half a second of sky, then a 2.3 second tilt down. The name is fixed in the sky, so it moves with the tilt. The product rolls in and stops. Hold for 2 seconds.
- **Mark:** a small logo draws on in 0.7 seconds on near-black and fades after 2.
- **Pacing:** opening shot 6 to 11 seconds, then 2 to 4 seconds a shot, details 1 to 3. 40 to 90 seconds in all.

## Sound

A film-style score does all the work. Our example has no sound effects.

- **Music:** quiet and wide at the start, with deep hits. Use `sounds/music.ogg` unless I ask for a new one. Put a hit on the red glow, one on the start of the track and one on the closing mark. `kit/compose.py` shows how the track is cut to fit.
- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. With a voice, keep the music about 14 dB quieter than it.
- **Sound effects (optional):** only if I ask. A few soft swishes as lights come on, never more than one per shot.
- **Mix:** about -14.5 LUFS, true peak -1.5 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** This style has almost no words, so the script is a shot list in plain sentences: what the light does, what part of the product we see, the three details, the dial's number, the name and the line under it. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **The product in 3D.** Import my file, or model the shape from my photos as `kit/shape.py` does: smooth volumes blended together, then meshed. Render it from the front, side, back and top and check it against my photos.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one, and give me the render time: time one frame of each shot and multiply.
4. **Stills.** Render one still per shot at full size, plus one frame halfway through each move. If the highlights look broken or lumpy, fix the shape first, then the lights.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Preview the moves.** Render every third frame small (448 px wide) and watch the timing.
7. **Render** each shot with the kit (see `kit/README.md`).
8. **Voice,** if there is one, in one take with word timings. Fit the holds to it.
9. **Join and mix** with `compose.py`. Line the deep hits up with the big changes.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do show the shape in light first and the real thing later.
- Do use one light colour per scene, and change it only on a cut or a big music hit.
- Do start very close and pull back. The slow part is at both ends, the fast part is in the middle.
- Do give the product something to reflect: one big soft light above, one long thin light at the side.
- Do match shapes across a cut, such as a dial and a wheel, at the same size and place.
- Do leave the sky empty so the name has room.
- Don't explain with captions. If a shot needs words, find a clearer shot.
- Don't light the whole product too early. Hold it back for at least a quarter of the film.
- Don't use red as decoration. One red scene, then tail lights only.
- Don't fill the driving shots with scenery. Pale sky, black ground and streaks are enough.
- Don't copy the example's car, name or number. Copy the look.

## Style values

```yaml
style: Ribbon Mist
format: 16:9, 24 fps
colour:
  stage: "#05090B"
  ribbon: "#4FB4C4"
  glow: "#EAFBFF"
  red: "#C8141C"           # one scene, then tail lights only
  deep: "#0F2E36"
  product: "#C9D8D6"
  mist: "#DCEBEC"
  track: "#1B2023"
  ink: "#1A3A42"
type:
  name: Michroma           # free, Google Fonts
  small: Inter             # free, Google Fonts
  name-size: 66px at 1080p, letter-spacing 0.3em, once
  number: 87px at 1080p, counts up
  captions: none
camera:
  rule: always moving, starts close, pulls back, ease in-out
  pull-back: 3s
  hold: 1s slow creep at the end of each shot
  lens: 60mm macro with a thin slice in focus, 50mm for the full view
light:
  ribbons: { drift: 1.5s, gather: 2.5s, hold: 1s, pulse: 1s }
  lamp: { draws on: 0.3s, one flicker, red glow: 1.6s }
  room: { black to mist: 1.5s }
  outline: { draws: 1.1s, product appears: 1.5s }
match-cut: { dial fill: 1.15s, fade: 0.33s, same centre, same radius }
track: { sky: pale mist, ground: black, streaks: teal, motion blur: on }
pacing: { opening: 6-11s without a cut, shots: 2-4s, details: 1-3s, total: 40-90s }
sound:
  music: { film-style score, deep hits on the big changes }
  sfx: none needed, or a few soft swishes on light coming on
  master: { loudness: -14.5 LUFS, true-peak: -1.5dB }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/ribbon-mist/) again and compare: every move in your video matches its clip there.
- The shape made of ribbons is easy to recognise as the product.
- Highlights run smoothly over every curve, with no dents or steps.
- The dial and the round part line up exactly through the fade.
- Only one light colour fills any scene.
- The name stays fixed to the sky while the camera tilts, and nothing crosses it.
- Three frames from your video look like the same series as `examples/keyframes/`.
- The name is spelled right, and any number about my product came from me.
- The final file plays from start to end with sound.
