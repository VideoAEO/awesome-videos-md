# Crimson Thread video style

A picture-book explainer with ink characters cut out on sand paper. One red thread runs through every scene and shows how everything in the story is connected. When it leaves on one side, it comes in from the other. Watercolour orange is saved for the moments that matter, and some of the story happens in chalk on black.

## At a glance

| | |
|---|---|
| **Good for** | Stories about how one thing spreads or connects: history, science, health, culture, where something comes from. Videos of 2 to 8 minutes. |
| **Not good for** | App demos, launch films, or topics that are mostly numbers. |
| **Best audience** | Curious viewers who like a story with their facts. |
| **Pros** | No camera, presenter or drawing skill needed. The thread makes the story easy to follow, and the only paid tool you need is Claude. |
| **Cons** | Every scene is drawn for your story, so a long video takes time to build. It needs a story with one clear link. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/crimson-thread
```

Then open and look at every image in `styles/crimson-thread/reference/` and pull a few frames from `styles/crimson-thread/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/crimson-thread/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the narrator says, from my content, and beside each line write what the character does and what gets drawn. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the narrator's voice if I want one, the drawings timed to it, and music or sound effects only if I want them, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Character, scenes and words | HTML canvas filmed in Chrome, starting from `kit/` | Required, free |
| Paper, ink and watercolour textures | Python: `kit/tex.py` makes them once | Required, free |
| Voice (optional) | **ElevenLabs**. Pick a voice that is warm, unhurried storyteller, with word timings | Record the script yourself, or tell the story without words |
| Music (optional) | A public-domain (CC0) track | Leave it out |
| Assembly | ffmpeg, and the font Special Elite (in `kit/`) | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic, script or article | An idea for the character, a brand colour, a logo for the end card |

**General vibe:** use made-up examples. Never show made-up facts as if they were real ones about my product.

**How much face:** there is no presenter in this style, so skip that question in stage 1. Ask instead who the character should be, and suggest three.

**Does not make:** product demo, promo, thought leadership, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example: Bruna, a sleepy bear, and a yawn that gets passed around. Nothing from any other video is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (36 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for the character and every move | Start from this code |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: design my own character and tell my own story. Don't reuse Bruna and her neighbours.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9. The picture changes 16 times a second and is exported at 24 frames a second.
- **Paper.** Sand colour with fine grain and soft stains.
- **Ink.** Flat dark cut-outs with a soft paper shadow. Outlines are 6 to 9 px, dry brush, with small gaps and a slight shimmer.
- **Thread.** One red line, 9 to 11 px, in every scene. It stands for one thing and keeps that meaning to the end. Almost nothing else is red.
- **Black world.** Near-black board with 6 to 8 px chalk lines.
- **Watercolour.** Orange with a wet, uneven edge. Keep it for the moments that matter.
- **Colours.** Sand paper `#DDD5C6`: the background of most scenes. Ink `#12110F`: outlines, hair, fur, big cut-out shapes. Cream `#ECE3D0`: clothes and paper objects. Skin `#D9CCB4`: faces, close to the paper on purpose. Thread red `#C73A2B`: the thread, and one or two small accents. Wash orange `#EE7A33`: watercolour skies and sweeps. Wash amber `#F4B24A`: the light end of the watercolour. Yolk `#EBCB57`: tiny accents: a beak, a bell, a clock. Wash grey `#9C978F`: hills, trees, feathers. Chalk `#EFECE6`: lines and words on black. Night `#0D0D0D`: the black world underground.

### On-screen type (set in code)

- **Closing line:** Special Elite, about 84 px. Ink on sand, centred.
- **Scene label:** Special Elite, 54 to 64 px. Ink on sand, in an empty corner.
- **Label on black:** Special Elite, about 60 px. Chalk white on black.
- **Tag on an object:** Special Elite, about 36 px. Ink on a cream card with a thin outline.

## Shot types

1. **The host, waist up.** Your character looks straight at the viewer. Flat paper behind, one or two props beside.
2. **The line-up.** Several people side by side with the thread running between them.
3. **The close look.** One big face and a magnifier. Good for the evidence, or for a question nobody has answered.
4. **The black world.** Night, underground or inside something. White chalk lines on black, and the thread keeps its red.
5. **Host and window.** The character does something on one side, and the world changes on the other.
6. **The colour sweep.** A large watercolour shape fills the screen and becomes the next scene.

## Motion and pacing

- **The host turns round and yawns.** Slide: the camera slides along a row of hanging clocks and stops at a black, furry shape. Turn: back, one side view, then the face. The whole turn takes about 0.3 s. Look: the eyes move first and the head follows. Thread: it comes out of the yawn and leaves the frame. That is your link to the next scene.
- **The thread is passed along.** Link: the thread reaches each mouth, and the yawn starts about 0.1 s later. Rhythm: a new yawn about once a second. Camera: follows the thread along the row, with a soft start and stop. Punch line: the dog goes last, the label is typed, and the thread leaves for the next scene.
- **A giant eye in the magnifier.** Rise: the owl comes up from below in about 0.5 s. Lens: she lifts it to one eye, and the eye becomes huge. Follow: both eyes follow the end of the thread along the branch. Blink: about 0.15 s, both eyes together.
- **Down into the black world.** Drop: the camera sinks from the trees to the soil in one move, with no cut. Switch: above ground is solid ink. Below, only chalk lines. Branch: the thread splits, and each branch makes a different animal yawn. Land: the camera stops at the last animal, then the label is typed.
- **One pull, and the sky turns orange.** Pull: the paw takes the cord, waits, then pulls down. Bleed: watercolour runs down the sky with a wet, uneven edge, in about 0.9 s. Sun: it turns from white to yolk yellow and sinks. React: Bruna watches first and yawns after.
- **A quilt fills the screen.** Lift: Bruna dips, then shakes the quilt up over the whole screen in about 0.7 s. Hidden cut: the scene changes while the screen is all orange. Reveal: the top edge drops in a slow wave and shows Bruna and the line-up in bed. End: red stitches run along the hem. This is the last bit of thread in the film.

## Sound

- **Voice (optional):** a warm, unhurried storyteller. It leads, and the pictures follow its words.
- **Music (optional):** soft and slow, under the voice.
- **Sound effects (optional):** real recordings of typing, paper and cloth, only a few in each scene.
- **Mix:** about -14 LUFS with a voice, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the narrator says, and what the character does. Give each scene one idea the viewer can see. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Character.** Design my character with the kit's drawing code: front, side and four expressions. Use the same one in every scene.
3. **Shots.** Pick one of the six shot types for each beat.
4. **Stills.** Draw one finished still per shot with the kit.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** If I want one, make it or use my recording, and get the time of every spoken word.
7. **Draw.** Start each scene from the closest one in `kit/`. Time each action to its word.
8. **Render** each scene (see `kit/README.md`), then join them with ffmpeg and add the sound.
9. **Check** a frame every half second: no clipped limbs, nothing crossing the words, the character the same in every scene.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do choose one thing the thread stands for, and keep that meaning to the end.
- Do get the thread, or something made of it, into every scene. When it leaves on one side, bring it in from the other.
- Do give your character a big, simple dark shape that is easy to spot at any size.
- Do leave a corner empty for the typed label.
- Do save the watercolour for the moments that matter.
- Do let characters look first and move second.
- Don't let the words shake or drift.
- Don't spread red around. If everything is red, nobody follows the thread.
- Don't add glossy shine or 3D. A soft paper shadow is fine.
- Don't move the camera and the characters fast at the same time.
- Don't type long sentences. The voice carries the story.
- Don't copy the example's story, character or words. Copy the look.

## Style values

```yaml
style: Crimson Thread
format: 16:9
frame-rate: { drawings: 16 a second, export: 24 fps }
paper: { colour: "#DDD5C6", texture: fine grain, soft stains }
black-world: { colour: "#0D0D0D", line: chalk "#EFECE6", 6-8px }
ink:
  colour: "#12110F"
  outline: 6-9px, dry brush, small gaps, slight shimmer
  shapes: flat cut-outs with a soft shadow, 8-14px
thread:
  colour: "#C73A2B"
  width: 9-11px
  rule: in every scene, leaves on one side and enters from the other
wash: { from: "#F4B24A", to: "#DE3A36", edge: wet and uneven }
greys: "#9C978F" watercolour, for hills, trees and feathers
face: { skin: "#D9CCB4", cheeks: orange, features: simple, eyes: small }
type: # free, Google Fonts
  font: Special Elite
  size: { label: 54-64px, closing line: 84px, tag: 36px }
  typing: about 17 letters a second
  still: true
motion:
  turn: { drawings: back, side, front, time: 0.3s }
  thread-to-reaction: 0.1s
  blink: 0.15s
  rise: 0.5s
  bleed: 0.9s, top to bottom
  sweep: 0.7s to full screen, scene changes underneath
  descent: about 5s, slow at both ends
  scene-change: hard cut, a sweep, or a camera drop
pacing: { new picture: 5-6s, paper: ~62%, black world: ~30%, colour: ~8% }
sound:
  voice: leads, warm and unhurried
  music: soft and slow, under the voice
  sfx: optional, typing, paper and cloth
  master: { loudness: -14 LUFS, peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/crimson-thread/) again and compare: every move in your video matches its clip there.
- The thread, or something made of it, is in every scene and enters from the side it left.
- Almost nothing else is red.
- The typed labels are short and hold still.
- The character is one big, simple dark shape you can spot at any size.
- Every word is spelled right.
- Every fact about my product came from me.
- The final file plays from start to end.
