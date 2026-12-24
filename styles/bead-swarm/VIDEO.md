# Bead Swarm video style

A swarm of small light beads turns on black while the AI thinks. A thin line types itself over dark, lifelike scenes, with two words in outlined slots. The beads draw an outline, a pencil drawing appears, and a hard cut shows the same thing for real. Then finished pictures flash past, eight a second, and the camera pulls back over an endless pale wall full of them.

## At a glance

| | |
|---|---|
| **Good for** | Launch films of 30 to 60 seconds for AI tools that make designs, pictures, products or rooms. |
| **Not good for** | Tutorials, dashboards and talking-head videos. |
| **Best audience** | Teams who would buy the product, on a launch post, LinkedIn, X or a home page. |
| **Pros** | Shows an AI thinking without showing a screen. Free tools only. |
| **Cons** | The real scenes take an hour or two to render, and you need many different pictures. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/bead-swarm
```

Then open and look at every image in `styles/bead-swarm/reference/` and pull a few frames from `styles/bead-swarm/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/bead-swarm/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| The agent | **Claude** (Claude Code, on **Opus 5.6** for the 3D scenes) | Required |
| Real scenes and finished pictures | Blender as a Python module (`kit/blender/`), or my own photos and clips | Required, free |
| Beads, words, drawing card and wall | Headless Chrome with Playwright, starting from `kit/scene.js` | Required, free |
| Pencil drawings | Python with OpenCV (`kit/blender/sketch.py`) | Required, free |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have |
| Assembly | ffmpeg, the Hanken Grotesk font (in `kit/fonts/`) | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name and logo, one example request in the user's own words, and 10 to 20 pictures of what the tool makes (1280 px or wider, all different) | A drawing or draft of one of them, and 10 or more plain product shots on white for the wall |

If I have no pictures, make them in Blender, as the example does. Objects, rooms and landscapes work well. Never pass off made-up pictures as my product's real output: tell me which ones you made.

**Does not make:** product demo, explainer, thought leadership, social short, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up design helper for lamp makers called "Tindrell". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (36 s, 16:9, with music) | Watch it first, start to end. Pull a frame every tenth of a second through each change |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six changes caught halfway | The target for each move |
| `kit/` | The code for every scene | Start from this code. Change the words, scenes and pictures; keep the timing and the easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my words, my name, my logo and objects that fit my product.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 24 frames a second.
- **The AI's world.** Near black, `#020304`, with one slow smoke of pale blue light, `#96B8C8`, from one side.
- **The beads.** 84 plain round beads, near white, `#D6EAF3`. They sit on a slightly rough ring that turns in 3D. Near beads are big and bright, far ones small and dim, and beads close to the camera blur. They are never coloured.
- **The real world.** Lifelike, dark and warm: evening outside, lamp light inside, shallow focus. One thing waits in the middle.
- **The drawing.** Brown pencil lines on cream paper, on a dark grey board with a faint dot grid. It uses the same camera as the real scene, so the two line up exactly.
- **The wall.** Pale grey, `#E4E5E6`, with a faint dot grid. Finished pictures, drawings and plain product shots, in uneven rows. Cursors carry coloured name tags.
- **Grain.** Light, on every dark scene. It also hides banding in the glow.

### On-screen type (set in code)

- **Font:** Hanken Grotesk (free, Google Fonts, in `kit/fonts/`).
- **Typed line:** weight 200, 78 px at 1080p, white, centred, low in the frame and clear of the main object. Two words sit in outlined slots with other choices faded above and below.
- **Scene lines:** weight 200, 72 to 92 px, one or two short sentences.
- **Status words and lists:** weight 300, 30 to 66 px, beside or around the ring.
- **Name:** weight 600, 190 px. A bead becomes the dot of the i. If my name has no i, let the bead land as a full stop or on a point of my logo.

## Motion and pacing

- **Gather:** one bright bead, then all the beads fly to their places in about 1.2 seconds. The ring passes the camera in 0.4.
- **Typed request:** about 10 letters a second, and it keeps typing through the cuts behind it. A slot opens in 0.2 seconds as its word starts. Two other choices slide out 0.14 seconds apart. Then one lit key goes down and light fills the frame.
- **Thinking:** a status word for a second, the ring comes close and blurs while three notes appear 0.17 seconds apart, it moves to the middle and words circle it for 1.2 seconds, the nearest biggest and brightest. Then the beads leave the ring and draw the outline of the thing in 0.85 seconds.
- **Drawing to real:** a bead crosses the card in 1.35 seconds and the drawing appears behind it, while the card straightens and fills the frame in 1.45. Hard cut to the real scene in the same framing. Its parts come to life one by one, 0.25 seconds apart.
- **Picture run:** the outline made of beads pulls back in 0.6 seconds and turns out to be one of forty, then a new picture every three frames for 2.5 seconds. Keep the main object near the middle.
- **Wall:** the last picture shrinks onto the wall, which slides off centre and leans two degrees. Cursors drop new pictures about 0.65 seconds apart and the middle picture swaps on the beat. After 4 seconds the camera speeds away with a slow roll, pictures smear, white rails streak, and everything turns white. The white then shrinks to one bead in 0.7 seconds, and that bead lands on the name.
- **Name:** the bead lands in 0.95 seconds, the closing line follows, and the beads fade.
- **Pacing:** most shots last one to four seconds. Put the fast run just before the wall.

## Sound

Music only by default. If I ask for effects, use CC0 sounds: a soft hit on the biggest cuts and small ticks on small moves.

- **Music:** soft and patient at first, then one clear lift exactly as the drawing starts. In our example that is at 16.0 seconds, at 120 beats a minute, and every scene change after it sits on a beat. Use `sounds/music.ogg` unless I ask for a new one.
- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. Keep the music about 16 dB quieter than it.
- **Mix:** about -15 LUFS, true peak -1.5 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** One line per scene: the problem in two short sentences, the request with its two slot words, three notes, the line over the real thing, the name and closing line. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Objects.** Pick the room, the one thing being made, three close-ups to type over, and the pictures for the run and the wall.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one.
4. **Stills.** Render one small, quick still per scene (`sh render.sh quick`), plus the drawing and the real version side by side.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Render** the 3D scenes and pictures with `render.sh`, then film the page with `shot.py` (see `kit/README.md`).
7. **Join and mix** with `assemble.py`.
8. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do use the beads whenever the AI is at work, and nowhere else for long.
- Do let the beads draw the thing they are about to make.
- Do line up the drawing and the real version exactly, then cut.
- Do keep words thin and few. Let the picture show through.
- Do put the fast run of pictures just before the wall, so the wall feels huge.
- Do give the wall real variety: finished pictures, drawings and plain product shots.
- Don't give the beads bright colours. They stay near white.
- Don't set lines over real scenes in bold.
- Don't let a scene stand still. The ring turns and the camera drifts.
- Don't fill the wall with near-copies of one picture.
- Don't start the final pull back fast. It should creep first, then rush.
- Don't copy the example's words, name or objects. Copy the look.

## Style values

```yaml
style: Bead Swarm
format: 16:9, 24 fps
colour:
  stage: "#020304"
  bead: "#D6EAF3"
  glow: "#96B8C8"            # soft, slow, always from one side
  real: { night: "#0B1830", light: "#FFB46A", wood: "#6A4327" }
  drawing: { paper: "#F1ECE1", pencil: "#30261F", board: "#2A2D31" }
  wall: "#E4E5E6"
  tags: ["#F0713A", "#3E6BF0", "#1FA36B", "#D6409F"]
type:
  font: Hanken Grotesk       # free, Google Fonts
  typed-line: { weight: 200, size: 78px at 1080p }
  status: { weight: 300, size: 64px at 1080p }
  list: { weight: 300, size: 30-66px at 1080p }
  name: { weight: 600, size: 190px at 1080p }
beads: { count: 84, ring-radius: 235-330px at 1080p, near ones bigger and brighter }
gather: { beads find their places: 1.2s, pass the camera: 0.4s }
typed-line: { speed: 10 letters a second, slot opens: 0.2s, choices: 0.14s apart }
think: { notes: 0.17s apart, words circle the ring: 1.2s, beads to outline: 0.85s }
draw: { bead crosses the card: 1.35s, card straightens: 1.45s }
real: { hard cut, same framing, parts light up 0.25s apart }
many: { one outline pulls back to forty: 0.6s }
picture-run: { new picture every: 3 frames, length: 2.5s }
wall: { creep: 4s, rush: 2.3s, turns white, shrinks to one bead: 0.7s }
name: { bead lands on the i: 0.95s }
grain: light, on every dark scene
pacing: { shots: 1-4s, picture-run: 8 a second, total: 30-60s }
sound:
  music: { soft for the first part, one clear lift as the drawing starts, 120 bpm }
  sfx: optional, a hit on big cuts and small ticks on small moves
  master: { loudness: -15 LUFS, true-peak: -1.5dB }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/bead-swarm/) again and compare: every move in your video matches its clip there.
- The typed line can be read at phone size over every scene behind it.
- The drawing and the real scene line up when you flick between them.
- The outline drawn by the beads is easy to name in half a second.
- No two pictures in the run look alike side by side.
- The music lifts on the frame where the drawing starts.
- Every picture is one we made or one I have the rights to.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and the final file plays from start to end with sound.
