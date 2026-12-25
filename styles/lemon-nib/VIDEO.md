# Lemon Nib video style

A dry, funny newspaper cartoon that explains something. Animals in a loose black brush line on warm white paper, flat grey brush marks for shade, and one lemon yellow on the thing that matters. The picture holds completely still, then one thing moves: a nose follows a coin, a tail puffs out, a mouse faints.

## At a glance

| | |
|---|---|
| **Good for** | Explaining something slightly absurd or annoying: fees, queues, rules, waste. Videos of 2 to 8 minutes. |
| **Not good for** | App demos, launch films and anything that has to look glossy. |
| **Best audience** | Curious viewers who like a dry joke with their facts. |
| **Pros** | No camera, presenter or drawing skill needed. The characters are drawn in code, so they look the same in every scene. |
| **Cons** | The jokes need care: each scene has to work as a small cartoon. It is slow and quiet, so it needs a good script. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/lemon-nib
```

Then open and look at every image in `styles/lemon-nib/reference/` and pull a few frames from `styles/lemon-nib/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/lemon-nib/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Characters, scenes and lettering | HTML canvas filmed in Chrome, starting from `kit/` | Required, free |
| Voice (optional) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use music only |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Assembly | ffmpeg | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic, script or article | A brand colour to replace the lemon, a logo for the end card, an idea for the character |

**General vibe:** use made-up examples. Never show made-up facts as if they were real ones about my product.

**How much face:** there is no presenter in this style, so skip that question in stage 1. Ask instead who the main character should be, and suggest three. Each needs one feature that can act: a long nose, big ears, a tail.

**Does not make:** product demo, promo, thought leadership, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example: Wilf the anteater, and why the other line always seems faster.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (38 s, 16:9, music, no voice) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for the pen, the lettering, the characters and every move | Start from this code |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: give me my own characters and story, not Wilf and the queue, unless I ask for them.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 24 frames a second, each drawing held for two frames.
- **Line.** Near-black brush pen, thick and thin, with small gaps. At 1080p, 6 to 7 px on the main character, 3 to 4 px on small figures, 2 to 3 px in grey for the background.
- **Shade.** A few flat grey brush marks down one side. No gradients, no soft shadows.
- **Stillness.** A held drawing is the same drawing. Lines and words never wobble.
- **Border.** A thin painted edge with broken brush marks, one mood colour per scene. None on a split screen.
- **Lemon.** On the thing to look at, and one item the main character always wears.
- **Empty paper.** About three quarters of the frame.
- **Colours.** Paper `#F1F0EB`: the background of every scene. Ink `#0E0E0E`: lines and lettering. Lemon `#E9E23A`: the scarf, coins, circles, the one thing that matters. Pale lemon `#EDE48E`: large yellow objects, last border. Light grey `#D9D9D6`: soft shading, plain border. Mid grey `#C4C5C4`: shadows on the floor. Warm beige `#E6DCD0`: border: the calm scenes. Cold blue `#D5DAE2`: border: the uneasy scene. Pink `#E3BDB4`: border: the shock, small props. Sage `#C9D1BF`: border: the answer, tortoise shell. Bread `#E3CDA6`: the loaf.

### On-screen type (set in code)

- **Big line:** drawn capitals, or Covered By Your Grace, about 90 to 110 px. Thick pen, two short lines at most.
- **Signs and speech bubbles:** the same capitals, about 45 to 65 px. Medium pen, one to four words.
- **Small note under a big line:** the same capitals, about 42 to 46 px. Thin pen, one short sentence.
- **Numbers on a screen:** the same capitals, about 90 px. Swapped, never rolled.

## Shot types

1. **Two characters, waist up.** The home shot. Plain paper, a sign, and one prop. The face does the work.
2. **Leaning over a counter.** Three characters and one number. Everyone looks at the same spot.
3. **Tiny next to huge.** A wide shot with a very small hero and one very large yellow object.
4. **Split by a wobbly wall.** Two places at once, with a rough grey line between them.
5. **A diagram made of characters.** The idea explained with the same animals, small, in rows.
6. **Big line and hero.** The one place where words lead. The hero stays beside them and keeps acting.

## Motion and pacing

- **Dead still, then a slow look at you.** Hold: nothing moves for a second or more. Only the eyes and a blink break it. Order: eyes first, then the snout, then the whole head turns to the camera, over about 1.2 s. Tail: follows about two drawings late, so it feels soft. Use it: for a joke that needs no words.
- **The number swaps, the nose follows.** Number: changes in one frame, with no roll or fade. Rhythm: one coin about every 0.75 s in ours. Acting: the snout bends toward each coin, so you look there too. Still: the tills, the mole and the paper do not move.
- **Something huge arrives.** Shadow first: it grows on the floor before the object lands. Arrival: rolls in over about 1 s, then wobbles a little. Reaction: the hero looks up, and the smallest character faints a beat later. Hold: then only a blink for about 1.3 s, so the size sinks in.
- **Meanwhile, over there.** Second half: fades in over about 0.5 s while the first half stays still. Bubbles: grow from a small wisp in about 0.3 s, then hold. Contrast: busy on one side, stuck on the other. Wall: a rough painted line, never a straight one.
- **The jolt.** Trigger: a sign slams down, then a short pause. Fur: blows out in about 0.3 s, then keeps fluttering while the body holds. Prop: the loaf flies up and lands on the floor in front of the hero. Border: turns pink for this scene only.
- **Drawn in, one row at a time.** Marks: loose dashes join into a finished drawing in about 0.4 s per row. Circle: a lemon ring hops from till to till, then stops. Words: they come last, once the picture is clear. Joke: the hero reacts a beat after the viewer.
- **He stays, the world changes.** Dissolve: the old place fades out in about 0.6 s while the hero stays put. The new one is drawn in over the next second. Path: a lemon line draws itself through the new scene. Crowd: each character sketches in along the line, back to front. Pay-off: the line moves up, and so does the hero.
- **Shots:** 3 to 13 seconds in a real video, about 6 on average. Hard cuts.

## Sound

- **Voice (optional):** a calm, dry narrator leads. The characters never talk, apart from short speech bubbles.
- **Music:** light and playful, about 15 dB under the voice. `sounds/music.ogg` is included.
- **Sound effects (optional):** a few quiet ones, only if I ask. None in our example.
- **Mix:** about -14 LUFS with a voice, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the narrator says, and what happens in the picture. Put the facts in the voice and the joke in the picture. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Characters.** Draw my main character from the side and from the front with the kit's pen, and use the same one in every scene.
3. **Shots.** Pick one of the six shot types for each beat. Say what stays still, what moves, and what is lemon.
4. **Stills.** One finished still per shot, drawn with the kit.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** If I want one, make it or use my recording, and get the time of every spoken word.
7. **Draw.** Start each scene from the closest one in `kit/scenes.js`. Time each action to its word.
8. **Render** with `run.sh`, then join the scenes and add the sound with `assemble.py`.
9. **Check** a frame every half second: no figures piled on each other, bubbles point at the right speaker, no clipped words.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do give the hero one feature that can act without words: a long nose, big ears, a tail.
- Do hold a drawing completely still, then move one thing.
- Do use lemon only on what matters in the scene.
- Do leave most of the paper empty.
- Do let the outline break and change thickness.
- Do keep the joke in the picture and the facts in the voice.
- Don't let the lines or the words wobble while nothing is happening.
- Don't add more than one strong colour.
- Don't use smooth zooms, slides or glossy shadows.
- Don't explain the joke in a caption.
- Don't fill every gap with a sound effect.
- Don't copy the example's story or words. Copy the look.

## Style values

```yaml
style: Lemon Nib
format: 16:9
frame-rate: { drawings: 12 a second, export: 24 fps, each drawing held for two frames }
paper: { colour: "#F1F0EB", border: painted, broken edge, 40-90px, one mood colour per scene }
border-colours: { calm: "#E6DCD0", uneasy: "#D5DAE2", shock: "#E3BDB4", answer: "#C9D1BF", ending: "#EDE48E" }
line:
  ink: "#0E0E0E"
  width: { hero: 6-7px, small figures: 3-4px, background: 2-3px in "#A9AAA9" }
  feel: brush pen, thick and thin, small gaps, ends that overshoot
  still: true
shading: { flat brush marks on one side, greys: ["#D9D9D6", "#C4C5C4"] }
accent: { lemon: "#E9E23A", large areas: "#EDE48E" }
type: drawn capitals (free font match: Covered By Your Grace)
motion:
  cuts: hard
  hold-before-move: 1-2s
  head-turn: about 1.2s, eyes lead, tail follows two drawings late
  bubble: 0.3s from a wisp
  sketch-in: 0.3-0.5s per figure or row
  number: swap in one frame
  split-fade: 0.5s
  dissolve-around-hero: old out 0.6s, new drawn in 1s
  big-arrival: { shadow first, 1s, then hold 1-2s }
pacing: { shot: 3-13s, average about 6s }
sound: { dry voice, light music 15 dB under it, few quiet effects, about -14 LUFS for YouTube }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/lemon-nib/) again and compare: every move in your video matches its clip there.
- Held drawings are completely still.
- Lemon is the only strong colour, and it is on the thing that matters.
- The main character looks the same in every scene.
- Words are still, spelled right, and stay up long enough to read twice.
- Every fact about my product came from me.
- The final file plays from start to end with sound.
