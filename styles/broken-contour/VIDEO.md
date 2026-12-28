# Broken Contour video style

A character drawn in one black pen line that never quite joins up: long dashes, short dashes and dots with round ends, on a near-white page. One flat turquoise is the only colour, and it goes on the one thing that matters. Feelings turn into objects: a letter that gets heavier, time that fills up like water, a head that pops open on a spring. The face hardly moves, and that is the joke.

## At a glance

| | |
|---|---|
| **Good for** | Feelings, habits, health, psychology and other ideas you cannot film. Videos from 1 to 5 minutes with a calm voice-over. |
| **Not good for** | Product demos, screen recordings and videos full of numbers. |
| **Best audience** | Teachers, coaches, health teams and brands with something human to explain. |
| **Pros** | Funny and touching with very little on screen. Every line is drawn in code, so no image tool is needed. |
| **Cons** | Each scene needs a clear picture idea, and the drawings are simple by design. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/broken-contour
```

Then open and look at every image in `styles/broken-contour/reference/` and pull a few frames from `styles/broken-contour/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/broken-contour/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the narrator says, from my content, and beside each line write what the character does and what gets drawn. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the narrator's voice if I want one, the drawings timed to it, and quiet music (no sound effects unless I ask), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Character and scenes | HTML canvas filmed in Chrome, starting from `kit/` | Required, free |
| Voice (optional) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use music only |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Assembly | ffmpeg, and the font Delius | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic, script or article | A logo for the end card, a brand colour, an idea for the character |

**General vibe:** use made-up examples. Never show made-up facts as if they were real ones about my product.

**How much face:** there is no presenter in this style, so skip that question in stage 1. Ask instead who the character should be, and suggest three.

**Does not make:** product demo, promo, thought leadership, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example: a hound who will not open a letter.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (37 s, 16:9, music, no voice) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for the pen line, the hound and every move | Start from this code |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: give me my own character and story, not the hound and the letter, unless I ask for them.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 24 frames a second, each drawing held for two frames.
- **Line.** Black, 7 to 9 px at 1080p, round ends, nearly the same width everywhere. Break it into long dashes, short dashes and dots with gaps of 24 to 37 px. The gaps stay in the same place on an object. Short strokes, eyes and letters are not broken.
- **Wobble.** A loop of three drawings, 1 to 2 px. Words never wobble.
- **White edge.** 25 to 35 px round the character and his things on black or turquoise.
- **Character.** Simple shapes, big eyes with heavy lids, blank expression. Same clothes in every scene.
- **Colours.** Paper `#FDFDFD`: the page, the character, the white edge round the character. Ink `#000000`: every line, and the whole background in heavy moments. Turquoise `#00CACC`: the one thing that matters in the scene. Turquoise water `#30D3D5`: the same turquoise at about 80%, so lines show through.

### On-screen type (set in code)

- **Main line:** Delius Regular, about 150 px. Black on white, up to three short lines, one key word underlined in turquoise.
- **Words on an object:** Delius Regular, about 120 px on a note. Black on white, part of the drawing.
- **Captions:** None, not used. The voice carries the script, so leave the page clear.

## Shot types

1. **The full scene.** The character in a simple room. Only the thing he is avoiding has colour.
2. **Face on flat colour.** A close-up looking straight at you, cut out with a thick white edge.
3. **The black page.** The background goes black, and only the character and his problem stay lit.
4. **The feeling as an object.** Worry becomes something you can see. Here, time fills up over his head.
5. **Hands and an object.** His own view of the thing that matters, big enough to read.
6. **End card.** A smile, one circle of colour and one short line.

## Motion and pacing

- **The room grows out of dots.** Start: Only two eyes and a nose on a white page. Lines: Dots stretch into dashes, and dashes stretch into lines, in about 1 s per object. Gaps: The lines never fully join. The gaps stay in the same place. Act: He looks at the letter, then hides in his collar.
- **Black closes in.** Sides: Two wavy black walls slide in and meet in about 0.65 s. Edge: A thick white edge appears round him, so he stays readable. Weight: The letter on his back grows by half in about 0.3 s and he sags.
- **Time fills up over him.** Pour: Colour pours in from the top and rises for about 4 s. See-through: The liquid is about 80% solid, so he shows faintly underneath. Float: His ears lift as the level passes them. Leave: Turquoise rises over the whole page in about 0.6 s and becomes the next background.
- **Things land on a blank face.** Fall: Each letter flutters down in about 0.6 s. Land: His head dips and his ears swing out, then settle in about 0.5 s. Face: His expression hardly changes. A slow blink and a look up are the whole joke.
- **The head pops open.** Cut: A line draws itself across his forehead in about 0.7 s. Open: The top pops up on a spring in about 0.3 s, a little too far, then settles. Out: Scribbled worries jump out, then one turquoise paper plane. Shut: It claps shut in about 0.2 s and he smiles.
- **A beam takes over the page.** Crack: A thin line of colour shows first. Widen: It opens slowly, then fast, until colour fills the whole page in about 1.7 s. Reveal: Cut to two paws holding the note. Hold: The note stays still long enough to read twice.
- **Pictures:** a new one every 3 to 4 seconds in a real video. Most sit on white; go black or turquoise when the feeling gets strong.

## Sound

- **Voice (optional):** a calm narrator leads. The character never talks.
- **Music:** soft and slow, well under the voice. `sounds/music.ogg` is included.
- **Sound effects (optional):** small and quiet, only if I ask. None in our example.
- **Mix:** about -14 LUFS with a voice, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the narrator says, and what the character does. Turn each feeling into one object the viewer can see. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Character.** Draw my character front and side with the kit's pen line, and use the same one in every scene.
3. **Shots.** Pick one of the six shot types for each beat, and say what is turquoise in it. One thing only.
4. **Stills.** One finished still per shot, drawn with the kit.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** If I want one, make it or use my recording, and get the time of every spoken word.
7. **Draw.** Start each scene from the closest one in `kit/scenes.js`. Time each action to its word.
8. **Render** each scene with `cap.py`, then join them with ffmpeg and add the sound.
9. **Check** a frame every half second: no clipped limbs, no lines crossing words, the white edge complete on dark pages.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do turn each feeling into one object: a weight, a flood, a lid.
- Do give colour to one thing per scene.
- Do keep the face almost still. A blink or a look up is enough.
- Do hold each drawing for two frames.
- Do put a thick white edge round the character on black or turquoise.
- Do leave most of the page empty.
- Don't join up the outlines. The gaps are the style.
- Don't add a second bright colour.
- Don't let words wobble with the lines.
- Don't add shading, shadows or textures.
- Don't slide or zoom the whole picture around. Let the drawing change instead.
- Don't copy the example's story or words. Copy the look.

## Style values

```yaml
style: Broken Contour
format: 16:9, 24 fps, each drawing held for 2 frames (12 a second)
colour:
  paper: "#FDFDFD"
  ink: "#000000"
  accent: "#00CACC"       # the only colour; swap for your brand colour
  liquid: accent at 80%, lines show through
line:
  width: 7-9px at 1080p, round ends, nearly the same width everywhere
  breaks: long dashes, short dashes and dots, gaps of 24-37px that stay put
  wobble: 1-2px, a loop of 3 drawings
white-edge: 25-35px round the character on black or turquoise
type:
  font: Delius            # free, Google Fonts
  main: { size: 150px at 1080p, lines: 3 at most, still }
character: { expression: deadpan, blink: slow, eyes do most of the acting }
motion:
  grow-from-dots: { time: 1s per object }
  black-closes-in: { time: 0.65s, wavy edge, from both sides }
  liquid-rise: { time: 4s, page fill: 0.6s }
  drop: { fall: 0.6s, settle: 0.5s }
  pop-open: { time: 0.3s, small overshoot }
  beam-open: { time: 1.7s, slow then fast }
  colour-shape-swell: { time: 0.5s }
pacing: { picture: 3-4s, white pages: ~60% }
sound:
  voice: calm, leads
  music: soft, well under the voice
  sfx: optional, small and quiet
  master: { loudness: -14 LUFS, true-peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/broken-contour/) again and compare: every move in your video matches its clip there.
- Outlines are broken, and the gaps stay put from one drawing to the next.
- Only one thing per scene has colour.
- The character looks the same in every scene.
- Words are still, spelled right, and nothing crosses them.
- Every fact about my product came from me.
- The final file plays from start to end with sound.
