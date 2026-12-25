# Pumpkin Pileup video style

One small cartoon character against far too much work: towers of folders, falling papers and a giant clock, in orange, peach and lilac on charcoal. Then one slide drops them into a clean white and blue world where the same papers line up. Flat shapes, a thin dry pencil outline that never quite sits still, and a small joke at the end of every disaster.

## At a glance

| | |
|---|---|
| **Good for** | Explaining a messy, overloaded problem and the thing that fixes it. Videos of 60 to 90 seconds, or a chapter opener in a longer one. |
| **Not good for** | Step-by-step app demos, detailed facts and figures, or serious news. |
| **Best audience** | Busy people who will see themselves in the character. |
| **Pros** | No camera, presenter or drawing skill needed. The character is drawn in code, so they look the same in every scene. |
| **Cons** | Each disaster needs its own idea and its own joke. It shows a feeling, not the details of a product. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/pumpkin-pileup
```

Then open and look at every image in `styles/pumpkin-pileup/reference/` and pull a few frames from `styles/pumpkin-pileup/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/pumpkin-pileup/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the narrator says, from my content, and beside each line write what the characters do and what gets drawn. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the narrator's voice if I want one, the drawings timed to it, and light music (no sound effects unless I ask), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Character, papers and scenes | HTML canvas filmed in Chrome, starting from `kit/` | Required, free |
| Voice (optional) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use music only |
| Music | `sounds/music.mp3`. Included, free to use | Already included |
| Assembly | ffmpeg | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic, script or article: what piles up, and what fixes it | A brand colour for the second world, a logo for the end card, an idea for the character |

**General vibe:** use made-up papers, messages and file names. Never show made-up facts as if they were real ones about my product.

**How much face:** there is no presenter in this style, so skip that question in stage 1. Ask instead who the main character should be, and suggest three. Each needs a big, readable face and simple clothes that can change colour.

**Does not make:** product demo, promo, thought leadership, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example: Digby the badger, who is running a village fete, and Marquill, a made-up app.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (37 s, 16:9, music, no voice) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for the character, the papers and every move | Start from this code |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: give me my own character and story, not Digby and the fete, unless I ask for them.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, stack the work above and below the character.
- **Shapes.** Flat colour, no gradients on objects, no soft shadows.
- **Outline.** Thin, dry and slightly rough, redrawn about 7 times a second. Movement itself is smooth, on every frame.
- **Character.** Big head, round body, tube arms and legs, mitten paws. Shirt and tie change colour with the world.
- **Two worlds.** Charcoal with orange, peach and lilac for the problem. White with blue and navy (or my brand colour) for the solution.
- **Empty space.** Leave plenty of plain background around the action.
- **Colours.** Charcoal `#322D31`: background of the first world. Pumpkin orange `#F47127`: papers, the clock, the tie. Peach `#FFB67C`: second paper colour, folder sides. Pale lilac `#E2DAFB`: used in both worlds. White `#FFFFFF`: columns, papers, the character. Shirt grey `#8B898C`: his shirt in the first world. Cobalt blue `#2F58E6`: his shirt and the main tiles in the second world. Navy `#07195F`: dark tiles, his tie. Ice `#E4EDF7`: light tiles. Ink `#0C0B0D`: fur, paws, thin outlines.

### On-screen type (set in code)

- **Product name at the end:** Schibsted Grotesk ExtraBold, 190 px. Tight letter spacing, ink on white.
- **Big number on a tile:** Schibsted Grotesk ExtraBold, about 155 px when close. White on blue, counts up in about 1 s.
- **Paper titles:** Schibsted Grotesk ExtraBold, 20 to 40 px. All capitals, two words at most.
- **Messages and file names:** Schibsted Grotesk Medium and Bold, 20 to 30 px. Who it is from in bold, then one short line.
- **Line under the name:** Schibsted Grotesk Medium, 50 px. One short sentence.

## Shot types

1. **Alone at the desk.** He sits in the middle of an empty charcoal frame. The calm before the pile.
2. **Tiny in a wide view.** The camera is far back. He is about a sixth of the height, and the work fills the rest.
3. **File city.** Stacks of folders seen from above at an angle, with file names on small labels.
4. **Papers everywhere.** Flat sheets at every angle. His face stays readable in the middle.
5. **Trapped in an object.** One giant everyday thing squeezes him. Here, the hands of a clock.
6. **Everything in order.** White world. The same papers are now tiles in a neat curved wall.

## Motion and pacing

- **The work grows into a wall.** Reveal: A strip of raffle tickets rolls in behind him while the camera pulls back in 1.1 s. Columns: White columns shoot up 0.03 s apart, each with a small bounce. Run: Four quick strides, then one hop for each column, until he meets the wall. Gag: His own column shoots up like a lift, then drops away. He hangs in the air, looks at us, and falls.
- **A city of folders closes in.** Grow: Folders drop onto the stacks one by one, each stack at its own speed. Labels: File names pop up about 0.3 s apart and type themselves in 0.5 s. Look: He looks one way, then the other, then scratches his head. Close: New stacks rise in front of him in under a second.
- **Messages carry him away.** Tie on: Each message is a balloon, and its string catches his wrist with a small tug. Add up: More arrive until his feet leave the ground, just before 2 s. Swing: He swings like a pendulum and kicks his legs. Exit: He shoots out of the top of the frame, straight into the next scene.
- **Three papers, then all of them.** One by one: Three papers float down, about 0.7 s each, onto a hand, a hand and his head. Blink: He blinks under the last one. Nothing moves for about a third of a second. Flood: The rest falls in just over 1 s and buries him. Joke: He peeks out and waves a white flag.
- **The clock closes on him.** Brace: He pushes two giant clock hands apart. Scribbles of his day shake behind him. Tick: Three ticks, 0.7 s apart. Each one snaps, then quivers. Squash: He gets thinner and taller, never smaller. Burst: The hands snap shut and he pops out in a burst of papers.
- **One slide between two worlds.** Ride: He slides feet first round a striped pole for 2.5 s, getting faster. Switch: The white world rises from below. The slide turns from orange to lilac to blue. Shirt: His shirt changes from grey to blue exactly at the line. Land: He shoots out of the open end and flies towards us, grinning.
- **One clap puts it in order.** Ring: The same papers, now blue, circle him. Clap: One clap, and in about half a second they become tiles in a curved wall. Wave: A wave runs through the wall as he points along it. Proof: The camera moves in to one tile and a number counts up in about 1 s.
- **Pacing:** about two thirds problem, a switch under 4 seconds, then a calmer solution with the longest shot. Hard cuts between disasters.

## Sound

- **Music:** playful and quick, about 158 beats a minute, no vocals. `sounds/music.mp3` is included.
- **Voice (optional):** let it lead, with the music about 15 dB lower.
- **Sound effects (optional):** one quiet, real recording on a big moment, only if I ask. None in our example.
- **Mix:** about -14 LUFS for YouTube, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** List three to five things that pile up, one feeling each: too tall, too many, too heavy, too late. Then the switch, then the fix. Give each disaster a small joke. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Character.** Draw my main character with the kit's shapes, and use the same one in every scene.
3. **Shots.** Pick one of the six shot types for each beat.
4. **Stills.** One finished still per shot, drawn with the kit.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** If I want one, make it or use my recording, and get the time of every spoken word.
7. **Moves.** Start each scene from the closest page in `kit/`. Time each hit to its word.
8. **Render** with `run.sh`, then join the scenes and add the sound with `assemble.py`.
9. **Check** a frame every half second: the face is readable, words are still, nothing is cut off by accident.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do show one feeling per scene: too tall, too many, too heavy, too late.
- Do keep the character small when the work is winning, and bigger when they are.
- Do give every disaster a small joke at the end, like the white flag.
- Do reuse the same papers in the second half, so the fix feels earned.
- Do leave plenty of empty charcoal around the action.
- Don't mix the two palettes. Orange belongs to the problem and blue to the solution.
- Don't fade between the two worlds. Let the character travel from one to the other.
- Don't put full sentences on screen, except in a message or under the name.
- Don't let the outline freeze. The slight wobble is what makes it look drawn.
- Don't wobble or shake the words you want people to read.
- Don't copy the example's story or words. Copy the look.

## Style values

```yaml
style: Pumpkin Pileup
format: 16:9
world-1: { bg: "#322D31", accent: "#F47127", second: "#FFB67C", soft: "#E2DAFB", white: "#FFFFFF" }
world-2: { bg: "#FDFDFE", accent: "#2F58E6", dark: "#07195F", soft: "#E2DAFB", light: "#E4EDF7" }   # swap accent for your brand
ink: "#0C0B0D"
type:
  font: Schibsted Grotesk
  name: { weight: 800, size: 190px at 1080p, spacing: -6px }
  on-objects: { two or three words, capitals on papers }
character:
  shape: big head, round body, tube arms and legs, mitten paws
  height: { wide shot: about 15% of frame, scene: 45-55%, close: 90% }
  outline: thin and dry, redrawn 7.5 times a second
  motion: every frame at 30 fps
  acting: blinks, looks before moving, mouth changes with each hit
motion:
  pull-back: 1.1s
  columns: { stagger: 0.03s, rise: 0.5s, small bounce }
  column-lift: { up 0.5s, away 0.2s, hang 0.25s, then fall }
  papers: { first three: 0.7s each, still: 0.3s, flood: 1.2s, joke after 0.4s }
  clock-tick: { every 0.7s, snap then quiver, squash the character }
  slide: { 2.5s ride, colours change at the line between worlds }
  clap: { tiles land within 0.5s }
  counter: 1s
pacing: { problem: two thirds, switch: under 4s, solution: calmer and longer }
sound:
  music: { playful and quick, about 158 bpm, no vocals }
  sfx: optional, quiet, real recordings
  master: { loudness: -14 LUFS, true-peak: -1dB }
voice-only-if-you-add-one: { name: "Bill - Warm, Trusted, Authoritative", id: qPESHlSSuE2QWQXMt6DT }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/pumpkin-pileup/) again and compare: every move in your video matches its clip there.
- The character looks the same in every scene, and only the clothes change colour.
- No orange in the second world and no blue in the first.
- Words are still, spelled right, and stay up long enough to read.
- Every fact about my product came from me.
- The final file plays from start to end with sound.
