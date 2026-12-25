# Marigold Cutout video style

A lively character explainer made like a moving collage. Paper cut-out characters act on bright painted backgrounds: marigold, cobalt, coral, off-white and a night sky. Props are grainy black-and-white cut-outs, people stand on torn paper cards, and flat labels open and type themselves. It moves at 12 drawings a second, so it feels handmade.

## At a glance

| | |
|---|---|
| **Good for** | Explaining an idea people think is dry or complicated, with some humour. Videos of 1 to 5 minutes. |
| **Not good for** | App demos, launch films, and serious or sad topics. |
| **Best audience** | Curious viewers, students and general audiences. |
| **Pros** | No camera, presenter or drawing skill needed. The characters look the same in every scene, and new points are easy to add as labels and props. |
| **Cons** | Every scene is busy, so it needs a clear script. New props take a little time to model. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/marigold-cutout
```

Then open and look at every image in `styles/marigold-cutout/reference/` and pull a few frames from `styles/marigold-cutout/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/marigold-cutout/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Characters, paper, labels and motion | HTML canvas filmed in Chrome, starting from `kit/moves/` | Required, free |
| Black-and-white props | **Blender**, with `kit/blender/`. Nine props are already in `kit/tex/` | Free. Or a photo you have the right to use, cut out and made black and white |
| Painted backgrounds | Python, with `kit/textures.py`. Ours are in `kit/tex/` | Free |
| Voice (optional) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use music only |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Assembly | ffmpeg | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic, script or article | Two or three brand colours for the backgrounds, a logo for the end card, an idea for the character |

**General vibe:** use made-up examples. Never show made-up facts as if they were real ones about my product.

**How much face:** there is no presenter in this style, so skip that question in stage 1. Ask instead who the main character should be, and suggest three. Each needs big eyes and one part that can act: a hat, a tail, a stretchy body.

**Does not make:** product demo, promo, thought leadership, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example: Hum the earworm, and why songs get stuck in your head.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (33 s, 16:9, music, no voice) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for the characters, paper, labels, props and every move | Start from this code |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: give me my own characters and story, not Hum, Dot and the earworm, unless I ask for them.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 24 frames a second, each drawing held for two frames.
- **Backgrounds.** One painted colour per scene. Marigold, cobalt and coral have three versions that swap every two drawings. Off-white and night stay still.
- **Characters.** Flat paper shapes with grain. The main one has an off-white sticker edge. People are built from mismatched papers: stripes, dots, checks, dry brush.
- **Props.** Black and white, hard contrast, grain, a soft shadow. One flat paper accent at most.
- **Torn cards.** Warm paper behind people, with grey fibre showing along the tear.
- **Small extras.** A thin grid that wipes on, an outline frame with a tab, corner brackets, four coloured dots that follow the beat. Two or three per scene.
- **Colours.** Marigold `#F9C521`: the first background, and the main one for characters. Cobalt `#5452FA`: background for ideas and lists. A deeper blue, #3B33F5, for labels and skin. Coral `#FA7C70`: background for asking and typing. Off-white `#EEECE7`: the calm background, and the sticker edge. Night `#0E0C18`: space scenes, with violet cloud. Teal `#12A88C`: the main character only. Lilac `#DDB2FA`: labels, squares, arms. Lime `#D2DB6B`: labels and squares. Red-orange `#FF5420`: labels, shoes, small accents. Torn paper `#F0DCCB`: the cards behind people. Ink `#26262A`: type and black labels.

### On-screen type (set in code)

- **Title boxes:** Tomorrow Bold, capitals, about 125 px. Two boxes, stepped, each a different colour.
- **Labels:** Tomorrow Bold, capitals, about 45 to 85 px. One to five words, the box opens first.
- **Window text:** Tomorrow Bold, about 75 px. Ink on an off-white window, with a cursor.
- **Small line under a title:** Tomorrow SemiBold, about 40 to 50 px. One short sentence.

## Shot types

1. **Character on a torn card.** One person stands on a paper card, and something unlikely happens to them.
2. **Stepped title boxes.** Two boxes of type, one big prop, and the character getting in the way.
3. **The typing window.** A flat window types a request. The things it names turn up around it.
4. **A list made physical.** Each point is an object you can see, with its label underneath.
5. **Night sky.** A dark scene for a bigger idea. Stars and lines carry it.
6. **Labels with cut-outs.** A label opens, then its object pops up from behind it.

## Motion and pacing

- **The head opens like a lid.** Lid: tips open in about 0.2 s, then settles. Peek: he pops halfway up, looks both ways for about 0.4 s, and ducks. Out: one long stretch in about 0.4 s, past the spot and back. Reaction: she watches him first, and only gets worried about a second after that.
- **Typed, then it turns up.** Window: opens from the top down in about 0.4 s. Typing: about two letters per drawing, with a cursor. Props: each one arrives as it is named: the trolley rolls in for "supermarket", the trumpet pops up for "trumpet". Acting: she looks at her phone until the tune starts, then sings along.
- **The record that skips.** Spin: steady for about a second at a time. Skip: the record snaps back to the yellow part in about 0.2 s. Hop: he jumps, his hat lifts off his head, and both land about 0.4 s later. Counter: pops at each skip: 1, 2, 3, then 48. Payoff: he ends up with half-shut eyes.
- **Pulled apart to show the parts.** Strain: he shuts his eyes halfway and pushes for about 0.4 s. Stretch: one gap opens every 0.75 s, each with a small bounce. Object: springs up in the gap in about 0.3 s with a yellow burst behind it. Label: opens under it, then types.
- **Stars joined one hop at a time.** Hop: about 0.35 s from star to star. Line: draws itself behind him. Star: turns gold and swells for a moment when he lands. Gap: the last star is missing. A dashed ring turns there while he wobbles on the edge.
- **Labels open, things pop up.** Label: the box opens in about 0.4 s, then types. Prop: pops up from behind the label in about 0.25 s, a little too far, then settles. Rhythm: one every 0.7 s. Acting: he gets more worried with each one, ducks behind the paper, then peeks.
- **Scenes:** 4 to 10 seconds in a real video, about 7 on average, with something new every second or two. Hard cuts.

## Sound

- **Voice (optional):** a warm, chatty narrator leads. The characters react but never talk.
- **Music:** a cheerful piano rag, about 15 dB under the voice. `sounds/music.ogg` is included.
- **Sound effects (optional):** a few quiet ones, only if I ask. None in our example.
- **Mix:** about -14 LUFS with a voice, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the narrator says, and what happens in the picture. Name one thing at a time, so each one can arrive on its word. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Characters.** Draw my main character with the kit's paper shapes, show three expressions, and use the same one in every scene.
3. **Shots.** Pick one of the six shot types for each beat. Say the background colour, which prop arrives on which word, and how the character reacts.
4. **Stills.** One finished still per shot, drawn with the kit.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** If I want one, make it or use my recording, and get the time of every spoken word.
7. **Draw.** Start each scene from the closest one in `kit/moves/film.js`. Time each action to its word.
8. **Render** with `run.sh`, then join the scenes and add the sound with `assemble.py`.
9. **Check** a frame every half second: nothing covers a face or a word, hats and hands stay inside the frame, every line stays up for at least a second once typed.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do give each scene one painted background, and change the colour often.
- Do keep photo props black and white, and grainy.
- Do let a thing arrive on the word that names it.
- Do give the character a reaction to everything: a look, a blink, a hat that jumps.
- Do put all type in flat boxes.
- Do use torn paper behind people, so they stand off the paint.
- Don't let the type shake along with the background.
- Don't colour in the photo props. One flat paper accent, like our record label, is enough.
- Don't move everything smoothly at 30 frames a second. It loses the handmade feel.
- Don't put more than one main action on screen at a time.
- Don't leave a character frozen while something happens next to them.
- Don't copy the example's story or words. Copy the look.

## Style values

```yaml
style: Marigold Cutout
format: 16:9
frame-rate: { drawings: 12 a second, export: 24 fps, each drawing held for two frames }
backgrounds:   # one per scene, painted, 3 versions that swap every 2 drawings
  marigold: "#F9C521"
  cobalt: "#5452FA"
  coral: "#FA7C70"
  off-white: "#EEECE7", still
  night: "#0E0C18" with violet cloud and stars, still
cut-outs:
  characters: { flat paper shapes, grain, off-white sticker edge 13px }
  people: { mismatched papers: stripe, check, dry brush, pencil outline }
  props: { black and white, hard contrast, grain, soft shadow, one flat paper accent at most }
  cards: { torn edge, "#F0DCCB", grey fibre showing at the tear }
labels: { flat box, colours: ["#DDB2FA", "#D2DB6B", "#FFC01A", "#FF5420", "#3B33F5", "#26262A"] }
type: Tomorrow 700 and 600 (free, Google Fonts)
extras: { thin grid, outline frame with a tab, corner brackets, four coloured dots, one grainy black square }
motion:
  label-open: 0.4s, then 1-3 letters per drawing, ghost letter in front
  window-open: 0.4s, top down
  prop-pop: 0.25s, overshoot, from behind a label
  card-slide: 0.3s
  grid-wipe: 0.4-0.5s
  long-stretch: 0.4s, overshoot, then settle
  scene-change: hard cut
acting: { look first, then move; blink about every 1-2s; hat and arms follow late }
pacing: { scene: 4-10s, average about 7s, something new every 1-2s }
sound: { warm voice, light music 15 dB under it, few quiet effects, about -14 LUFS for YouTube }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/marigold-cutout/) again and compare: every move in your video matches its clip there.
- Words never shake, even though the paint does.
- Photo props are black and white.
- The main character looks the same in every scene.
- Words are still, spelled right, and stay up long enough to read twice.
- Every fact about my product came from me.
- The final file plays from start to end with sound.
