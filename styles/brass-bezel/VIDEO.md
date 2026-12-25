# Brass Bezel video style

A dark, polished demo style with a presenter. The stage is almost black with a soft pool of blue light. The speaker's face and a small live 3D scene sit side by side in thin brass frames. Lines type themselves in a panel, and each part of the scene arrives as its line ends.

## At a glance

| | |
|---|---|
| **Good for** | Tutorials and explainers about something you can show working: software, AI tools, a process. YouTube videos of around 8 minutes. |
| **Not good for** | Emotional stories, light and airy brands, very short promos. |
| **Best audience** | Buyers and users who want to see it work before they try it. |
| **Pros** | Looks polished and technical. Every point has a small live demo beside your face, and screen recordings fit right in. No 3D software needed. |
| **Cons** | Needs a speaker on camera (your own footage or an AI avatar), and each demo has to be planned and drawn. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/brass-bezel
```

Then open and look at every image in `styles/brass-bezel/reference/` and pull a few frames from `styles/brass-bezel/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/brass-bezel/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content, and beside each line note what the demo shows, and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| The 3D demos | **three.js**, starting from `kit/moves/demos.js` | Required, free. Included in `kit/moves/` |
| Frames, panels, titles and typing | **JavaScript canvas**, filmed frame by frame in Chrome with Playwright, starting from `kit/moves/` | Required, free |
| Presenter | **HeyGen** (your digital twin or a stock presenter) | Your own webcam or camera footage. No face: make the demo frame full width |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Your own voice from the face footage |
| Screen walk-through | Your own screen recording, 1920x1080 or larger | Leave it out and stay with the framed scenes |
| Fonts | Hanken Grotesk and JetBrains Mono. Included in `kit/moves/` | Already included |
| Assembly | ffmpeg | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic or script, and three to six things you can show working | Presenter footage (1920x1080 or larger), one or more screen recordings (1920x1080 or larger), a logo |

**General vibe (no product files):** use small 3D scenes of plain objects that act out the idea. Never show made-up results or screens as if my product made them.

**Does not make:** promo, product demo, thought leadership, social short, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up tool called "Cratewold" that plans how to load a delivery van. Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (35 s, 16:9, silent) | Watch it first, start to end. It squeezes every move together, so a real video is much slower |
| `examples/keyframes/` | Seven frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Eight more moments, most caught halfway | The target for the landing windows, the docking face, the closing line of light, the half-built scene, the moving marker and the lighting wall |
| `kit/` | The code for every scene and demo | Start from this code. Change the words, objects and colours. Keep the frames, the light and the timing |

Copy the look, not the content: use my subject and my words, not our van story.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, put the demo frame on top, the face frame below it and the typed panel between them.
- **Stage.** Almost black, `#05070D`, with one soft pool of blue light, `#22344F`, behind the frames. Tiny amber dots every 75 px and a faint warm haze along the top. Keep it quiet.
- **Face frame.** Rounded corners, 28 px, with a 5 px brass edge that runs from `#E9C584` to `#8A6839`. Tall beside a demo, wide in other scenes. Use the footage exactly as filmed. Never cover the face.
- **Demo frame.** The same shape: an 11 px navy border with a thin brass line outside it.
- **Demos.** Small live 3D scenes: simple rounded shapes, soft shadows, one bright backdrop colour each. They always move, even as small tiles. This is the only place for bright colour.
- **Panels.** Navy glass, `#1E2A44` to `#0C1220`, with a soft warm light on the top edge. Typed lines and labels live here.
- **Brass coin.** A small round tick that pops on the corner of a panel when something is done.
- **Title plate.** A glowing brown plate between two lines of light, alone on the stage.
- **Screen walk-through.** The recording fills the frame. The face sits in a brass-edged circle, 336 px across, bottom right.
- **Amber.** `#F4A950`, only for what is being typed, said or counted right now.
- **Brand colours.** If I have them, use them inside the demos. Keep the stage dark and the edges brass.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

Sizes at 1080p.

- **Title plate:** Hanken Grotesk Bold, about 105 px, cream, last word amber with a soft glow.
- **Spoken words:** Hanken Grotesk Bold, 50 to 70 px. Amber while a word is said, then cream.
- **Big number:** Hanken Grotesk Bold, 90 px. Cream while it counts, amber when it stops.
- **Typed line:** JetBrains Mono Medium, 27 to 36 px, cream, with an amber block cursor. Under about 40 letters.
- **Label:** JetBrains Mono SemiBold capitals, 24 px, wide spacing, gold `#F0D59A`.

## Motion and pacing

Frames glide and stop. Only the 3D objects have weight: they drop, land and settle once.

- **Demo windows land.** One every 0.35 seconds around the face: fade in, rise 24 px, grow from 92% to full size. Each is already moving. Then the rest dim, one lights up at the edge and a small panel types what it is.
- **The face docks.** The full picture shrinks into a tall brass frame in 0.65 seconds, and the demo opens in the space it leaves. A request types at about 21 letters a second.
- **A line of light opens a chapter.** The picture closes to a thin line in 0.5 seconds, the line draws in to the width of the title in 0.4, and the plate unfolds in 0.45. It holds about 2 seconds and grows by 3%.
- **Typed lines build the scene.** About 34 letters a second. Each part arrives as its line ends. The last line switches on a light. The camera drifts slowly round the whole time.
- **The voice drives the picture.** A route or a chart draws itself in about 1 second. A bright marker runs along a voice line, an object moves in step with it, and each stop and word lights as it is said.
- **The wall wakes up.** Small dim tiles land out of order around the face inside 1.2 seconds. Light runs once round them in 1 second while a number counts up. One tile steps forward to 1.5 times its size.
- **End card.** The circle grows back to the full picture and a name plate opens.
- **Cuts.** Hard cuts between scenes.
- **Pacing.** In a real video, about half the time is screen walk-through, a third framed scenes, and the rest full-frame face. Explain the idea in framed scenes first, then show it on real screens. Something new lands every few seconds.

## Sound

- **Voice:** leads. One clear, close take for the whole script.
- **Music:** none. This folder ships no music, and our example is silent.
- **Sound effects:** none needed. If I ask for some, add one soft tick on the brass coin, well under the voice.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken script in chapters. Beside each line, note the scene and what the demo does. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Plan the demos.** One small 3D scene per point. Pick plain objects that act out the idea.
3. **Cost check.** The demos cost nothing. If I want an AI face or voice, tell me the HeyGen and ElevenLabs cost first.
4. **Sheet.** Film one frame per scene with `kit/moves/cap.py`, number them, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Voice and face.** Make or take in the voice, get the word timings, then make the face footage from the same audio, so the lips match.
6. **Draw the demos.** Write each scene in `demos.js`, then film them to frames with `demos.py`.
7. **Build the scenes** from the pages in `kit/moves/`. Each scene is one function of time. Move the landing times to the word timings.
8. **Film** each scene with `cap.py`.
9. **Join and mix** with `kit/assemble.py` as the starting point. It makes a silent film; add the voice with ffmpeg.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do put the face and the demo in matching frames with the same thin brass edge.
- Do let every demo move, even the smallest tile.
- Do bring in each part of the scene as its line finishes typing.
- Do keep the stage dark, so the bright demos do the work.
- Do keep amber for what is being typed, said or counted right now.
- Do come back to the full-frame face when you change subject.
- Don't fill the stage with glow. The light sits behind the frames and on the title plate.
- Don't colour-grade the face to match the stage. Leave your footage as filmed.
- Don't cover the face with a window or a label.
- Don't let the frames bounce. Only the 3D objects drop and settle.
- Don't type long sentences. Keep one line under about 40 letters.
- Don't copy the example's words, name or van story. Copy the look.

## Style values

```yaml
# Style values for Claude to follow. You don't need to edit these.
style: Brass Bezel
format: 16:9   # all sizes below are at 1920x1080
stage: { edge: "#05070D", pool of light: "#22344F" behind the frames, amber dots every 75px at 50%, faint warm haze along the top }
frames:
  face: { docked 525x855, beside a route 705x495, under a scene 567x255, in the wall 732x438, radius 28px, brass edge 5px "#E9C584" to "#8A6839" }
  demo: { navy border 11px, brass line 2px outside, hairline inside, radius 24px }
  circle: { 336px across, bottom right, over screen recordings }
panel: { "#1E2A44" to "#0C1220", radius 24px, warm light on the top edge }
presenter: { footage as filmed, no grade }
demos: { live 3D scenes drawn in code, simple shapes, soft shadows, one bright backdrop colour each }
type:
  titles: Hanken Grotesk 750, ~105px   # free, Google Fonts
  spoken words: Hanken Grotesk 700, 50-70px
  typed: JetBrains Mono 500, 27-36px   # free, Google Fonts
  labels: JetBrains Mono 600 capitals, 24px, wide spacing
  colours: { text: "#FBF1DC", key word: "#F4A950", label: "#F0D59A", code: "#9FC3F2" }
motion:
  window-land: { 0.35s, every 0.35s, rise 24px, scale 0.92 to 1 }
  dock: { 0.65s, ease in and out }
  typing: { request: 21 letters a second, plan: 34 letters a second, amber block cursor }
  plate: { close 0.5s, gather 0.4s, unfold 0.45s, hold ~2s, grows 3% }
  object-drop: { 0.5s, one small settle }
  route: { draws in 1s, stops light as they are said }
  coin-tick: { 0.4s, small overshoot }
  wall: { tiles land in 1.2s, light runs round in 1s, count 1.2s, lift 1.5x }
sound:
  voice: leads
  music: none
  sound effects: none
  finished mix: { loudness: -14 LUFS, loudest peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/brass-bezel/) again and compare: every move in your video matches its clip there.
- Every demo is moving, and each part arrives as its line ends.
- No window, label or circle covers the face, and the lips match the voice.
- Face and demo frames have the same thin brass edge.
- Amber marks only what is being typed, said or counted.
- Text stays perfectly still once it lands.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every claim about my product came from me.
- The final file plays from start to end with sound.
