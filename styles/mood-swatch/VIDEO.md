# Mood Swatch video style

A cartoon character acts out your advice in soft, nearly empty rooms whose colours change with the mood. Worry is hot orange or dark purple. Relief is light blue, green or yellow. Every feeling turns into something the character can hold, carry or throw away.

## At a glance

| | |
|---|---|
| **Good for** | Advice about people and feelings: hard talks, work habits, nerves, health, manners. Videos of 3 to 8 minutes. |
| **Not good for** | App demos, data-heavy topics and hard news. |
| **Best audience** | Viewers who want kind, practical advice. |
| **Pros** | No camera, presenter or drawing skill needed. The character looks the same in every scene, and the only paid tool you need is Claude. |
| **Cons** | The character has to act, so each scene needs its own poses. That takes more building than a slide-style video. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/mood-swatch
```

Then open and look at every image in `styles/mood-swatch/reference/` and pull a few frames from `styles/mood-swatch/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/mood-swatch/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Voice (optional) | **ElevenLabs**. Pick a voice that is warm and unhurried, with word timings | Record the script yourself, or tell the story without words |
| Music (optional) | A public-domain (CC0) track | Leave it out |
| Assembly | ffmpeg, and the font Pangolin (in `kit/`) | Free |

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

The folder holds our own example: Gus, who can never say no, learns to do it kindly. Nothing from any other video is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (31 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for the character and every move | Start from this code |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: design my own character and tell my own story. Don't reuse Gus and the Plain Courage series.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 24 frames a second. Characters are drawn 12 times a second, scribbles 8; the camera moves at 24.
- **Line.** Dark brown ink, never pure black, 5 to 6 px at 1080p, with a rough edge and a little extra weight in the middle.
- **Rooms.** One soft vertical blend, darker corners, fine paper grain and a gently curved floor. Lots of empty space, hardly any furniture.
- **Character.** Same body and clothes in every scene. The eyes move first, then the head, then the hands.
- **Words.** One or two short lines, on a rough brush swatch, and still once they arrive.
- **Colours.** Pressure orange `#F66F36`: rooms where things pile up. Amber `#FF9410`: blends and warm swatches. Lilac `#B99AEE`: thinking and unsure. Storm violet `#4B2F80`: the worst moment. Teal `#4FA5A3`: calm rooms and the jumper stripe. Sky `#7AD6D4`: clear, open rooms. Lime `#C6FFBF`: the answer, the good news. Butter `#FFFBD2`: swatches behind words. Pale pink `#FBE4FA`: a second swatch colour. Ink `#33241F`: lines and lettering.

### On-screen type (set in code)

- **Tips and list lines:** Pangolin, about 85 px. Ink on a pale swatch, one colour per line.
- **Speech bubbles:** Pangolin, about 60 px, much bigger for one shouted word. Ink in a pale bubble with a thick dark edge.
- **Panel labels:** Pangolin, 60 to 90 px. On a swatch at the top of each strip.
- **Words on an object:** Pangolin, about 105 px. Pale butter straight on the drawing.
- **Joined-up writing:** Drawn in code as one line, about 150 px tall. Used once, when a thread turns into words.
- **End card:** Pangolin, about 130 px. Two short lines on two swatches, with a small credit line under them.

## Shot types

1. **Character in an empty room.** The whole body, a curved floor and one soft colour. Lots of space for bubbles.
2. **Close-up under pressure.** A closer shot with a scratchy shadow and zigzags. The face does the work.
3. **Speech bubble.** A bubble pops up beside the head, one or two words only.
4. **Three strips.** The same person three ways, side by side, so the viewer can compare.
5. **Tips on swatches.** The list builds on one side while the character acts out each line.
6. **Feeling turned into a thing.** A worry becomes a thread or a rock he can hold, or a storm around him.

## Motion and pacing

- **Pressure piles up, then the camera jumps in.** Pop: a bubble pops in, and another thing lands in his arms. Push: the camera jumps closer in about 0.2 s, with motion blur. Shadow: a scratchy shadow grows behind him. Hold: only the eyes, zigzags and small lines keep moving.
- **A speech bubble wipes to the next room.** Start: he starts to say no, but the word shrinks away. Pop: the wrong word pops up in its place. Swell: the bubble grows past the edges in about 0.6 s. Arrive: the next room is already inside it.
- **A knot turns into words.** Scribble: a messy knot shakes over his head, redrawn 8 times a second. Back: the camera pulls back in about 0.4 s to show the chair. Pull: he pulls the loose end and the knot unwinds. Write: the same line writes the words in about 1.6 s.
- **Three ways to do it, side by side.** Slide: three strips slide in from alternate edges, about 0.3 s each. Act: each strip has the same person with a different pose and face. Choose: the best one widens and pushes the others aside. Shine: a soft starburst opens behind the answer.
- **Tips arrive on brush swatches.** Paint: a swatch brushes in, and the words appear with it in about 0.3 s. Act: he does what the line says: breathes, points, zips his mouth. Wait: more than a second before the next line. Stay: every line stays, so the list can be read at the end.
- **The mood changes in one go.** Heavy: a worry sits on him as a rock, in a dark storm. Turn: he stands up, and the rock shrinks to a pebble in about 0.4 s. Colour: sky, floor and clouds all change in that same moment. Flick: he looks at the pebble and flicks it away.

## Sound

- **Voice (optional):** warm and unhurried. It leads, and the pictures follow its words.
- **Music (optional):** light, well under the voice.
- **Sound effects (optional):** small and short, or none.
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

- Do pick the feeling first, then the room colour.
- Do turn each worry into a thing the character can hold, carry or throw away.
- Do keep the character in the same clothes, on the same body, in every scene.
- Do leave a lot of empty room around the character.
- Do let the eyes move first, then the head, then the hands.
- Do put words on a swatch and keep them still.
- Don't use more than one or two short lines of text at a time, unless it is a list.
- Don't redraw everything on every frame. It gets too smooth and loses the hand-drawn feel.
- Don't fill the room with furniture and detail.
- Don't use pure black lines or flat, even backgrounds.
- Don't change the room colour when the feeling has not changed.
- Don't copy the example's story, character or words. Copy the look.

## Style values

```yaml
style: Mood Swatch
format: 16:9, 24 fps
character:
  outline: "#33241F", 5-6 px at 1080p, rough edge, a little thicker in the middle
  drawings: 12 a second (each one held for 2 frames)
  acting: eyes, then head, then hands; blinks; hair and beard follow late
  clothes: the same in every scene
rooms:
  background: one soft vertical blend, darker corners, fine paper grain
  floor: a gentle curve, one flat colour
  pressure: ["#F66F36", "#FF9410"]
  storm: ["#4B2F80", "#8A3F93", "#EE6A5B"]
  unsure: ["#D393CB", "#6F4FA0"]
  calm: ["#4FA5A3", "#C6FFBF"]
  relief: ["#8FDDEB", "#FFF3A6"]
words:   # Pangolin, free on Google Fonts
  swatch: ["#FFFBD2", "#DDFBF8", "#FBE4FA", "#C6FFBF", "#FFB254"], rough brush edge
  case: mostly lower case
  movement: none once they have arrived
motion:
  camera-jump: { time: 0.2s, a little blur }
  bubble-pop: { time: 0.25s, small overshoot }
  bubble-wipe: { time: 0.6s, next room inside }
  thread-writes: { time: 1.6s }
  strips: { time: 0.3s each, from alternate edges }
  swatch-line: { time: 0.3s, then over 1s before the next }
  mood-change: { time: 0.4-0.9s, sky and floor and object together }
  scribbles: { 8 drawings a second }
pacing: { room: 3-6s, small change inside: about every second }
sound:
  voice: leads
  music: light, well under the voice
  sfx: small and short, or none
  master: { loudness: -14 LUFS, peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/mood-swatch/) again and compare: every move in your video matches its clip there.
- The room colour matches the feeling, and changes only when the feeling does.
- The character has the same body and clothes in every scene.
- No more than two short lines of text at once, unless it is a list.
- The rooms are mostly empty.
- Every word is spelled right.
- Every fact about my product came from me.
- The final file plays from start to end.
