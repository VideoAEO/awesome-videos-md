# Volt Cursor video style

A launch film for an AI agent, told by two mouse cursors. Each has a slanted name tag: neon yellow for the helper, lilac for the person. The person types one plain request. The helper then builds a node canvas (boxes, one per step, joined by cables) at speed: nodes drop into dashed slots, slack cables snap from port to port, and pictures fill in. A wrong wire turns a node red until the helper fixes it. Grey pictures get their colour, one is pulled out, and the film ends on giant white words across moving pictures and a leaning yellow logo.

## At a glance

| | |
|---|---|
| **Good for** | Launches of AI agents, automation, no-code and creative tools in 30 to 60 seconds. Anything that works in steps can be shown as nodes. |
| **Not good for** | Calm or formal brands, talking-head videos, step-by-step tutorials. |
| **Best audience** | Makers, designers and marketers, on X, YouTube or a launch page. |
| **Pros** | Shows what a tool does without a single screenshot. Free tools only: no image or video model. |
| **Cons** | Needs good pictures or clips to fill the canvas. The small text in the nodes is texture, not meant to be read. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/volt-cursor
```

Then open and look at every image in `styles/volt-cursor/reference/` and pull a few frames from `styles/volt-cursor/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/volt-cursor/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the prompts, statements and giant words from my content, plus a spoken script only if I want a voice, and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6** if you need Blender pictures) | Required |
| Canvas, cursors, wires, prompts and words | **JavaScript canvas**, filmed frame by frame in Chrome with Playwright, starting from `kit/film/` | Required, free |
| Pictures and short clips in the nodes | Your own product photos and clips | **Blender** through its Python module (`pip install bpy`), starting from `kit/board.py`. Free |
| Fonts | Hubot Sans, Sofia Sans Extra Condensed, Special Gothic Expanded One. Included in `kit/fonts/` | Already included |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (not part of this style; only if I ask) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, as in the example |
| Assembly | ffmpeg | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, thought leadership, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), the three to six steps the product does, and 6 or more pictures it makes or works on (1200 px wide or more) | One to three short clips (1280x720 or more, 3 seconds or longer), a brand colour |
| Thought leadership | The idea in one sentence and its three to six steps | A logo, pictures |
| Social short | Product name, a logo, one step to show and 3 or more pictures | A date for the last line |

**General vibe (no product files):** thought leadership can use a made-up subject of your own. Never show made-up results as if my product made them.

**Does not make:** product demo, explainer, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up tool called "Tugwick" that plans and shoots product pictures. Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (34 s, 16:9, with the style's music) | Watch it first, start to end. Step through the cursor moves frame by frame |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moments caught halfway | The target for the hopping letters, the filling slots, the slack cable, the red node, the fan and the sliding words |
| `kit/` | The code for every scene | Start from this code. Change the names, nodes, pictures and words. Keep the cursor feel and the timing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product and my words, not our skateboard.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, stack the nodes in one column and run the wires downwards.
- **Canvas.** Charcoal `#181818` with a square grid in `#101010`. Flat: no glow, no gradient, no glass. Only cursors and loose cards have a soft shadow.
- **Two cursors.** A rounded arrow with a slanted tag behind it. Helper: `#F0FF41`, tag with a small plug icon and a short name in capitals. Person: `#D5CDEB`, tag "ME" or my name. Dark ink on both. Nothing else on screen uses the yellow except the send button, my name block and the waiting slots.
- **Nodes.** Dark olive-grey cards, `#1E1F1A`, thin edge `#5D5E57`, round corners. Title in white capitals, ports (the dots a cable plugs into) in pink, orange, violet, blue or mint on the edges, a grey pane `#3D3D3D` for the text or picture.
- **Slots.** Before a node lands, a dashed yellow box waits where it will go.
- **Cables.** 4 to 6 px, in the port's colour, hanging in a soft curve.
- **Prompts.** A big grey rounded box on `#2B2B2B`, my photo attached at the left, one request in large type, a round yellow send button.
- **Statement card.** One pale card, `#EDECEA`, with two short lines in black capitals. It is the breather.
- **Giant words.** White capitals, font size 325 px at 1080p (letters about 230 px tall), on plum black `#1F1923`, three lines, each shifted sideways, crossing the edge of a moving picture.
- **Red.** Only for the one mistake.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Main:** Hubot Sans Regular, one weight for everything.
- **Tags:** Sofia Sans Extra Condensed Bold, about 55 px at 1080p.
- **Logo in our example:** Special Gothic Expanded One, leaned forward. Use my own logo instead.

## Motion and pacing

- **Cursor.** It eases from stop to stop on a slightly bowed path. The arrow turns to face where it is going; the tag follows about 0.09 seconds late. It dips a little on every click.
- **Name block.** A sliver widens in about 0.5 seconds, letters hop up 0.05 seconds apart, a cable drops and a small tag swings on its end.
- **Slots fill.** A node pops in at 70% size and grows to fill its box in 0.24 seconds with a small overshoot. The next lands 0.17 seconds later. When all are in, the wires shoot out together and the pictures appear 0.09 seconds apart.
- **Cable.** Grab, about 0.85 seconds of slack dragging, snap with a small wobble, a ring pulse at the port, picture in 0.1 seconds later.
- **Mistake.** Red in 0.1 seconds, one shake, held for about a second. The red goes the moment the wire comes out.
- **Fan.** Opens in 0.5 seconds. Each picture takes its colour in 0.2 seconds as the cursor passes, one every 0.29 seconds. The person pulls one out over about 0.65 seconds.
- **Giant words.** Slide in over 0.6 seconds, fast then slow, 0.08 seconds apart, then drift slowly against the picture.
- **Tags on film.** Each slides open in 0.4 seconds, 0.23 seconds apart, joined by a short peg.
- **Words in a prompt.** Fade in one at a time, 0.12 seconds each.
- **Cuts.** Hard, on the beat. Scenes last 1 to 5 seconds. 30 to 60 seconds in all.

## Sound

A dry, bass-heavy electronic beat that does the clicking. No sound effects.

- **Music:** use `sounds/music.ogg` unless I ask for a new one. Its drums come in at 5.58 seconds: put the first cut to the canvas there. It runs at 128.95 beats a minute, so one beat is 0.4653 seconds. Set every scene length to a whole number of beats.
- **Voice:** none. If I ask for one, use one take for the whole script with the ElevenLabs voice above, and keep the music about 15 dB quieter than it.
- **Sound effects:** none. The drums land on the clicks.
- **Mix:** about -15 LUFS, true peak -1.5 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: two or three prompts in the person's own plain words, the node names, one two-line statement, one mistake and its fix, two sets of three giant words, three short tags and an end line. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Pictures.** Sort my pictures into the canvas, the fan and the full-screen film. If any are missing, render them in Blender from `kit/board.py`: one set per picture, once in grey and once in colour.
3. **Cost check.** This style spends no image or video credits. Say so, and give me the render time if Blender is used.
4. **Sheet.** Film one frame per scene with `kit/film/cap.py`, number them, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Build** the scenes in `kit/film/scenes.js`. Each scene is one function of time, with its length in beats.
6. **Check** every cursor stop: the arrow's tip must touch the port, card or button it acts on.
7. **Film** all frames with `cap.py`.
8. **Join and mix** with `assemble.py`. First edit the block at its top (scene times, stills) to match your film. For another size, change `W` and `H` in `kit/film/lib.js` and the canvas size in `film.html`, then move the layouts to fit.
9. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do give each cursor one colour and one name, and keep them all the way through.
- Do turn the arrow to face where it is going, and let the tag follow late.
- Do show an empty dashed slot before each node, so the eye knows where to look.
- Do let something go wrong once, and let the helper fix it.
- Do cut on the beat.
- Do save real pictures and film for the pay-off.
- Don't use yellow for anything but the helper, your name, the send button and waiting slots.
- Don't slide a cursor in a straight line with a fixed arrow.
- Don't expect people to read the small text in nodes. It is texture; the big words tell the story.
- Don't add glows, gradients or glass. Everything is flat, apart from a soft shadow under cursors and loose cards.
- Don't hold a canvas shot still. Always creep, push or pan.
- Don't copy the example's skateboard, words or name. Copy the look.

## Style values

```yaml
# Style values for Claude to follow. You don't need to edit these.
style: Volt Cursor
format: 16:9, 30 fps
colour:
  canvas: { fill: "#181818", grid: "#101010", step: 120px }
  helper: "#F0FF41"             # cursor, tag, send button, name block, waiting slots
  person: "#D5CDEB"
  chat: "#2B2B2B"
  pane: "#3D3D3D"
  node: { fill: "#1E1F1A", edge: "#5D5E57", radius: 26px }
  slot: { fill: helper at 7%, edge: dashed helper at 60% }
  plum: "#1F1923"               # title, giant words, end
  paper: "#EDECEA"
  alarm: { fill: "#5A2226", edge: "#D8414D" }
  ports: ["#FF8DF0", "#FFA02E", "#A884FF", "#5FA8FF", "#7DE8B4"]
type:
  main: Hubot Sans 400           # free, Google Fonts. One weight for everything
  tags: Sofia Sans Extra Condensed 700
  giant: { font size: 325px at 1080p, capitals, 3 lines, each shifted sideways }
  prompt: { size: 105px at 1080p, lower case, 2 lines }
cursor:
  arrow: 66px, rounded, turns to face its path, slightly bowed path
  tag: slanted block (lean 0.27), sits behind the arrow, angle 0.09s late
motion:
  slot-to-node: { from: 0.7 scale, overshoot: back 1.5, time: 0.24s, next: 0.17s later }
  wire: { grab, slack while moving 0.85s, snap with a damped wobble, ring pulse 0.4s }
  picture-in: { delay: 0.1s, fade: 0.4s, zoom: 1.16 to 1.02 }
  alarm: { red in 0.1s, one shake, gone the moment the wire is out }
  fan: { open: 0.5s, card every 0.29s, colour fade 0.2s }
  giant-words: { slide: 0.6s ease-out, 0.08s apart, then drift }
  tags-on-film: { slide open 0.4s, 0.23s apart, joined by pegs }
  words-in-prompt: 0.12s each
  cuts: hard, on the beat
pacing: { scene: 1-5s, total: 30-60s }
sound:
  music: { dry bass-heavy electronic, 120-130 bpm, drums enter on the first canvas cut }
  sfx: none
  master: { loudness: -14 to -16 LUFS, true-peak: -1.5dB }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/volt-cursor/) again and compare: every move in your video matches its clip there.
- Yellow means the helper, my name, the send button or a waiting slot, and nothing else.
- Every cursor touches what it clicks, and never covers the words being read.
- Every cable ends exactly on a port.
- Every prompt and statement stays on screen, complete, for at least half a second.
- Cuts land on the beat.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every claim about my product came from me.
- The final file plays from start to end with sound.
