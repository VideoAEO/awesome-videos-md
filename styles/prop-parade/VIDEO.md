# Prop Parade video style

A vertical short where the speaker is cut out and dropped into a new place every few seconds. Giant 3D props jump in beside them, paper stickers flip open under a beam of light, two words glow like a neon sign, and one warm orange holds it all together. Voice led, with light music.

## At a glance

| | |
|---|---|
| **Good for** | Shorts, Reels and LinkedIn videos of 20 to 60 seconds that explain one surprising idea about a product, a habit or a market. |
| **Not good for** | App demos, serious news and long lessons. |
| **Best audience** | People scrolling on a phone who decide in the first two seconds. |
| **Pros** | Looks like a studio shoot with a prop team, but the props and rooms are built in code. No image credits to buy. |
| **Cons** | Every line needs its own prop, so a long script takes a lot of building. Needs a clip of someone talking. |

You are building a finished vertical short in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/prop-parade
```

Then open and look at every image in `styles/prop-parade/examples/keyframes/` and pull a few frames from `styles/prop-parade/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/prop-parade/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write which prop, sticker or place is on screen and how it arrives. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the props, moves and captions timed to it, and quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code, Opus 5.6 for the 3D props) | Required |
| Props and rooms | **Blender** as a Python module, starting from `kit/props.py` | Your own photos of real objects, with the background removed |
| Cutting out the speaker | Robust Video Matting with ONNX Runtime (`kit/matte.py`) | Required, free |
| Words, light and every move | HTML canvas filmed in Chrome, starting from `kit/pp.js` | Required, free |
| The speaker | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone against a plain wall |
| Voice | The voice in the speaker footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts Lexend, Instrument Serif and Playfair Display | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Social short | The idea in one sentence, and a clip of a person talking (1920x1080 or larger, head and shoulders, good light) | A logo or name for the wall, your brand colour, photos of your product |

**General vibe:** props are everyday objects that show the exact thing being said. Never use another company's logo or product as a prop. Any number on screen must be mine.

**How much face:** recommend about 60% for this style. The speaker is in most scenes, with one or two prop-only scenes between.

**Does not make:** product demo, testimonial, long explainer. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up app called "Chimbrook" that chases late invoices. The speaker is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (23 s, 9:16, music only) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `kit/` | The code for every prop and move | Start from this code. Change the props, words and footage; keep the type, timing and layouts |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my props and words, not our clock, torch, calendar and coffee, unless my script needs one.

## Look

- **Frame.** Made for 9:16 at 25 frames a second. For 16:9, put the speaker on one side and the prop on the other.
- **Speaker.** Background removed, colours exactly as filmed. Never tint them to match a scene.
- **Two kinds of object.** Real 3D props stand in rooms. Objects with a crumpled white paper edge sit on the flat orange page.
- **Blur.** Every fast move is blurred by averaging 9 to 25 moments inside one frame. Everything that has landed is sharp and still.
- **My brand colour** takes the place of the orange in the page, lamps, props and wall.

- **Hot orange** `#F47F31`: the page, lower half.
- **Pale sand** `#E9E2DA`: the page, top edge.
- **Deep orange** `#EE6A1C`: the page, bottom edge, and small props.
- **Amber glow** `#FFA526`: glowing words, circles and lines.
- **Ice glow** `#8FDCFF`: the first number, and thin lines on the globe.
- **Night brown** `#1A0E06`: behind the globe.
- **Sticker paper** `#F4F1EA`: the crumpled edge around stickers.
- **Caption white** `#FFFFFF`: captions, with a soft dark shadow.

### On-screen type (set in code)

- **Caption:** Lexend SemiBold, 60 px. White, soft dark shadow, about 80% of the way down the frame. One to three words at a time.
- **Glowing phrase:** Instrument Serif Italic, 165 to 210 px. Two words, lit like a neon sign, behind the head or on the chest.
- **Counting number:** Playfair Display Italic SemiBold, 300 px. Runs up or down, then the unit appears beside it.
- **Sign on the wall:** Lexend Bold, as a 3D sign, about 150 px. Your name, behind the speaker in the last scene.

## Shot types

1. **The hook.** The speaker, close, in a soft-focus room. A caption sits on the chest.
2. **Prop beside the speaker.** The speaker steps back and a prop about half the frame high stands next to them.
3. **Stickers in a beam.** No speaker. Objects with a crumpled paper edge sit on the orange page, and light picks one out.
4. **The globe.** Night. A glowing globe turns behind the speaker while small envelopes pop up on it.
5. **The tilted prop.** One big prop hangs on the orange page, with a sticker and a counting number in front.
6. **The table.** The speaker sits at a table with props in front and your name on the wall behind.

## Motion and pacing

Everything arrives fast and blurred, goes a little too far, then settles and holds still. Nothing drifts.

- **The giant prop jumps up.** Step back: The picture pulls out from the close face in about 0.4 s, with heavy blur. Jump: The prop shoots up from the bottom edge in about 0.35 s, goes past its spot, then drops back. Ring: If it is an alarm clock, its bells shake for half a second. Cross out: A paper sticker lands in front, turns grey, and a glowing line scribbles over it in 0.3 s.
- **A light finds the late one.** Flip: The torch turns to face you like a card, in 0.3 s. Steps: Stickers move at half speed, one step every second frame, so they feel hand-made. The light stays smooth. Sweep: The beam swings across in about a second, and a sticker flips up wherever it lands. Circle: The light goes back to the late invoice and a glowing circle draws around it in 0.45 s.
- **The page turns to night.** Night: The orange page fades to dark brown in about 0.5 s while the speaker gets smaller. Rise: The globe comes up from behind the shoulders and keeps turning slowly. Pins: Small envelopes pop up on the land, a few at a time. Lines: Thin blue arcs of light jump from one envelope to the next.
- **Swing to the prop, stamp it, count it.** Swing: The whole picture swings left in half a second and the prop lands from the right. Stamp: For example, a rubber stamp drops, hits and lifts off, leaving PAID behind. Count: The number runs fast, then slows, from blue to amber. Unit: The word beside the number comes last.
- **Fly in, then the words light up.** Fly: The camera dives through the picture and lands in the next room, in about 0.4 s. Dim: The room lights turn down first, so the words have something to glow against. Light: The words show faintly, flicker, then light up behind the head in about 0.25 s. Many to one: Dozens of envelopes fly in and become a single one.
- **The wall and the table slide in.** Wall: The wall slides in from the side in about 0.5 s. Table: The table and its props rise from below at the same time. The speaker stays in the middle. Glow: A bright edge runs around the prop being named, in under a second. Closer: The picture moves in on it in about 0.35 s, holds, then goes back.
- **Pacing:** a new place about every three seconds, never more than six. Come back to the plain orange page between the bigger scenes.

## Sound

- **Voice:** leads everything. Each prop lands on the word that names it.
- **Music:** light and bouncy, 18 dB or more quieter than the voice. `sounds/music.mp3` is ready to use.
- **Sound effects (optional):** one soft whoosh or knock on the four or five biggest moves, no more.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the speaker says, and which prop or place is on screen. One prop per idea. Mark the one phrase that glows. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types. Never use the same place twice in a row.
3. **Cost check.** Props, rooms and words spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit, with a real cut-out frame of the speaker.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Speaker and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Cut-out.** Run `kit/matte.py`, then look at the hair and hands on ten frames before going on.
8. **Props.** Build each one in `kit/props.py`. Render a quick test first, then the final.
9. **Build** each scene from `kit/pp.js`, each prop on its spoken word.
10. **Render** with `kit/cap.py`, join with ffmpeg and add the voice and music.
11. **Check** a frame every half second: nothing over the eyes or mouth, no caption on a busy prop, no gap under the speaker, no clipped words.
12. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do pick props that show the exact thing being said.
- Do make at least one prop taller than the speaker's head.
- Do blur every fast move, then hold the picture still.
- Do keep one main colour in the page, props, lamps and wall.
- Do move the speaker aside before a prop lands.
- Do light up one phrase in the video, two at most.
- Don't leave the speaker in the same place for more than about six seconds.
- Don't let a caption sit on top of a busy prop. Move it up or down.
- Don't tint or filter the speaker to match a background.
- Don't cover the eyes or mouth for more than a moment.
- Don't use another company's logo or product as a prop.
- Don't give every object a paper edge. Real props stand in rooms, stickers sit on the flat page.
- Don't copy the example's words, props or name. Copy the look.

## Style values

```yaml
style: Prop Parade
format: 9:16, 1080 x 1920, 25 fps
colour:
  page: { top: "#E9E2DA", upper: "#F6A264", lower: "#F47F31", bottom: "#EE6A1C" }
  amber-glow: { core: "#FFF0B0", edge: "#FFA526", light: "#FF7A08" }
  ice-glow: { core: "#F2FCFF", edge: "#8FDCFF", light: "#4CB6F5" }
  night: "#1A0E06"
  sticker-paper: "#F4F1EA"
type:
  captions: Lexend SemiBold, 60px, white      # free, Google Fonts
  glowing-words: Instrument Serif Italic, 165-210px    # free, Google Fonts
  numbers: Playfair Display Italic SemiBold, 300px     # free, Google Fonts
layout:
  caption: { y: 1545px, 1800px under stickers, 1258px over the table }
  speaker-close: { face about 45% of the frame wide }
  speaker-with-prop: { moved right, prop about half the frame high on the left }
moves:
  prop-in: { from below, 0.35-0.5s, overshoot about 10%, then still }
  step-back: 0.4s
  fly-through: 0.4s
  swing: 0.5s
  stickers: { flip open 0.2-0.3s, new drawing every 2nd frame }
  glowing-word: { room dims, word flickers, lit in 0.25s }
  glowing-line: 0.3-0.45s
  number: { runs 0.5s, holds, runs again, blue to amber }
  move-in: { 1.35x, 0.35s }
  blur: { 9 to 25 moments averaged per frame, fast moves only }
stickers: { edge: crumpled white paper, 3 cut-outs that swap, soft shadow }
speaker: { background removed, colours as filmed }
start-and-end: { mirrored tiles zoom in and out, 0.3s }
pacing: { new background: about every 3s, longest: 6s, total: 20-60s }
sound:
  voice: leads all the way
  music: { light and bouncy, about 108 bpm, 18dB or more under the voice }
  sfx: optional, 4-5 soft hits at most
  master: { loudness: -14 LUFS, true-peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/prop-parade/) again and compare: every move in your video matches its clip there.
- The speaker has a clean edge around the hair, and the bottom of the cut-out never shows.
- Every prop shows the thing being said, and lands on that word.
- Captions can be read on a phone in every scene.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every number came from me.
- The final file plays from start to end with sound.
