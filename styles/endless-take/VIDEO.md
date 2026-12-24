# Endless Take video style

One camera move that never cuts. It opens in space on a night planet, a bright edge turns the planet into a mesh of lines, and the camera dives through cloud into a real place at sunrise. The place becomes its own blue wireframe twin while a white prompt bar types a question. One subject then changes look again and again as new requests are typed, bursts apart, and its pieces land as the tiles of an app window. The tiles end as city lights under the logo.

## At a glance

| | |
|---|---|
| **Good for** | Big product launches and brand films, 30 seconds to two minutes, where people should feel the size of an idea. |
| **Not good for** | Tutorials, quick social clips, talking-head videos. |
| **Best audience** | Buyers, press and early users, on a launch page, YouTube, X or an event screen. |
| **Pros** | Looks like a film budget with free tools: no image or video model. One idea flows into the next, so people keep watching. |
| **Cons** | Slow to render: about two hours for 36 seconds on a computer with no graphics card. Each new place takes real scene work. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/endless-take
```

Then open and look at every image in `styles/endless-take/reference/` and pull a few frames from `styles/endless-take/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/endless-take/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| The place, its blue twin and the other looks | **Blender** through its Python module (`pip install bpy`), starting from `kit/` | Required, free |
| Planet, cloud dive, labels, prompt bar, app window | **Python** with NumPy, Numba, OpenCV and Pillow, starting from `kit/` | Required, free |
| Your product screens | Screenshots you send, redrawn as one clean white window | A made-up window in the same style (general vibe only) |
| Sound effects | The set in `sounds/`: whoosh, dive, typing, click, burst. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have |
| Assembly | ffmpeg, the Inter font | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, thought leadership, explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), the place the story happens in, two or three requests a user would type, and 1 to 3 product screenshots (1600 px wide or more) | Brand colour, real figures for the labels |
| Thought leadership | The idea in one sentence and the place it happens in | A logo |
| Explainer | The one system or place to explain, and three to five facts to pin to it | A logo, sources for the facts |

**General vibe (no screenshots):** thought leadership and an explainer can end on a plain made-up window or on the logo alone. Never show made-up figures as if they were real ones about my product.

**Does not make:** product demo, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up weather tool for wind farms called "Solvane". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (36 s, 16:9, with the style's music and sounds) | Watch it first, start to end. Pull a frame every half second through each change |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six changes caught halfway | The target for the mesh edge, the cloud break, the ground sweep, the torn edge, the burst and the tiles leaving |
| `kit/` | The code for every scene | Start from this code. Change the place, the subject, the words and the window; keep the camera, the timing and the way changes travel |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my place, my product and my words, not our valley, balloon and wind farm.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 24 frames a second. For 9:16, keep the subject in the middle third and put captions above it.
- **One path.** Plan the whole film as one camera path before building anything. Every scene is a stop on that path.
- **Space.** Black `#030406`, a planet that fills half the frame, a thin rim of blue air, city lights in amber, one small sun. The other half stays dark for the words.
- **The real place.** A wide view at sunrise from low altitude: real haze, long shadows, one body of water, one group of objects the story is about. It must pass for a photo.
- **The blue twin.** The same scene and the same camera with every surface swapped for navy `#0A1630` and pale blue lines `#7CC4FF`: height contours, a ground grid, glowing edges on the objects that matter. Nothing else changes.
- **The subject.** One simple object with a clear outline (ours is a balloon). It appears early in the distance, then carries the look changes.
- **The looks.** The whole world changes, not only the subject. Ours: photo-real, cut paper, toy bricks. Pick materials that feel far apart.
- **The prompt bar.** A plain white pill low in the frame, 600 px wide at 720p, dark text, a round send button that turns black when the request is complete.
- **Alert orange** `#FF8A3C` marks only the items that need attention.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Inter (free, Google Fonts).
- **Captions:** Medium, about 50 px at 1080p, white, one short sentence in the empty side of the frame.
- **Prompt text:** Regular, about 30 px at 1080p.
- **Labels:** SemiBold name and Regular reading, 22 to 26 px at 1080p, on a hairline that leads to the object.
- **Logo:** SemiBold, about 93 px at 1080p, once, at the end.

## Motion and pacing

- **Pull-back:** the planet shrinks for 2.6 seconds, ease in and out.
- **Mesh edge:** a bright line crosses the planet in about 1.4 seconds. Behind it: triangles and coastlines on a dark ball. A second edge brings the planet back in daylight.
- **Dive:** 2.3 seconds from the planet to white, slow then very fast. Cloud thickens over the last 0.8 seconds. The place swaps while only sunlit cloud fills the frame, and it clears in about 0.6 seconds while the camera keeps moving.
- **Twin sweep:** a cyan edge runs over the ground from the camera to the horizon in about 0.6 seconds, following real distance, so near things change first. It then carries on up through the sky: never let the whole sky change in one frame.
- **Prompt bar:** drops in over 0.18 seconds, types 12 to 15 letters a second, the button fills on the last letter, the change starts 0.1 to 0.4 seconds later, and the bar fades in 0.3 seconds.
- **Labels:** each line grows out of its object, 0.1 seconds apart. When the answer lands, the ones that matter turn orange and pulse.
- **Look change:** about half a second. The edge is made of the new material: torn paper for paper, square tiles for bricks. The subject keeps its place, size and pose.
- **Burst to app:** the subject breaks into hundreds of pieces, some passing the camera. The world fades to a white page in 0.3 seconds, the pieces slow, turn and land as the tiles of a chart over about a second.
- **Close:** one button press, then the tiles leave the window, shrink to points of light in about 1.2 seconds and settle as city lights. The logo fades in under a rising sun in 0.65 seconds.
- **Never** a hard cut. If two scenes can't be joined by a move, add cloud, a sweep or a burst between them.
- **Pacing:** 10 to 20 seconds a scene in a long film, 3 to 8 in a short one, changes of half a second to two and a half seconds. 30 to 130 seconds in all.

## Sound

One piece of music builds from start to end. Effects are few and sit on the changes.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. With a voice, keep the music about 14 dB quieter than it.
- **Music:** wide and electronic, a quiet start that lifts as the camera breaks out of the cloud. Use `sounds/music.ogg` unless I ask for a new one. Line its lift up with the cloud break.
- **Sound effects:**

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Whoosh | The mesh edge, the ground sweep, each look change, tiles leaving | "A soft wide airy whoosh, no tone" |
  | Dive | The dive through cloud (once) | "A long rushing wind that swells then falls away, no tone" |
  | Typing | Each prompt typing in (trim to its length) | "Quiet laptop keyboard typing, steady" |
  | Click | The send button, the app button | "A soft dry key click, no tone" |
  | Burst | The subject breaking apart (once) | "A deep soft crunching hit with a short tail" |

- **Mix:** about -15 LUFS, true peak -1.5 dB or lower. The levels used are in `kit/assemble.py`.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: two short captions for space, the question typed in the real place, the answer (which labels turn orange), two look requests and one request that turns the scene into the product, what the window shows, and the closing line. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Camera path.** List the stops, what is in frame at each, and how each scene turns into the next. Save it as `storyboard.md`.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one, and give me the render time: time one frame of each scene and multiply.
4. **Stills.** Render one still per stop at full size, plus one frame halfway through each change. The real place must look like a photo before you go on. If it does not, fix the light, the haze and the ground first.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Preview the path.** Render the whole path small (480x270, a frame every second) and fix anything the camera clips through.
7. **Render** each scene with the kit (see `kit/README.md`). Run the real place, its twin and each look from the same camera path so they line up exactly.
8. **Voice,** if there is one, in one take with word timings. Fit the holds to it.
9. **Join and mix** with `assemble.py`. Line the music's lift up with the cloud break.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do keep the camera moving through every change. The move is what joins the scenes.
- Do start each change at one spot and let it travel: across the planet, over the ground, out from the subject.
- Do show the same place twice, real and as a blue twin, from exactly the same camera.
- Do let the subject keep its place and size when the look changes.
- Do keep captions small and short, in the empty side of the frame.
- Do hide the biggest jump, space to ground, inside a cloud.
- Don't cut hard between scenes. Turn one into the other.
- Don't fill the frame with text. One short sentence at a time is enough.
- Don't use orange for decoration. It means "look here".
- Don't rush the wide shots. Hold them long enough to feel the size.
- Don't copy the example's valley, balloon, words or name. Copy the look.

## Style values

```yaml
style: Endless Take
format: 16:9, 24 fps
colour:
  space: "#030406"
  air: "#4F9BFF"
  city-light: "#FFB054"
  sunrise: "#F6CB84"
  twin: { bg: "#0A1630", line: "#7CC4FF" }
  alert: "#FF8A3C"         # only for what needs attention
  page: "#F6F8FB"
  ink: "#161A22"
type:
  font: Inter              # free, Google Fonts
  caption: { weight: 500, size: 50px at 1080p, one short sentence, empty side }
  prompt: { weight: 400, size: 30px at 1080p }
  label: { weight: 600 name + 400 reading, size: 22-26px at 1080p, on a hairline }
  logo: { weight: 600, size: 93px at 1080p, once }
camera:
  rule: one path, never stops, no hard cuts
  pull-back: 2.6s ease in-out
  dive: 2.3s, slow then very fast, white-out in 0.8s, clears in 0.6s
changes:
  mesh-sweep: { time: 1.4s, bright leading edge }
  twin-sweep: { time: 0.6s, from the camera to the horizon }
  look-swap: { time: 0.5s, subject keeps its place }
  burst-to-app: { world to white: 0.3s, tiles settle: 1s }
prompt-bar: { drop: 0.18s, typing: 12-15 letters a second, change starts 0.1-0.4s after send, fades: 0.3s }
caption: { in: 0.7s, out: 0.4s }
pacing: { scenes: 10-20s in a long film, 3-8s in a short one, changes: 0.5-2.5s, total: 30-130s }
sound:
  music: { about 105 bpm, one long build }
  sfx: [soft whoosh on sweeps and dives, typing, click, one deep hit on the burst]
  per-minute: 20-30
  master: { loudness: -15 LUFS, true-peak: -1.5dB }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/endless-take/) again and compare: every move in your video matches its clip there.
- There is no hard cut anywhere: step through each change frame by frame.
- The real place and its twin line up exactly at the sweep.
- The labels stay pinned to their objects while the camera moves.
- The labels, the answer and the app window tell the same story: the same names, times and numbers.
- Captions never sit on a bright or busy part of the picture.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
