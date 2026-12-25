# Mint Asphalt video style

A money story told on a cartoon street. A presenter talks to camera, one vehicle (or any object you pick) stands for the choice, and a fat bar under it splits into mint for what you keep and coral for what it costs. Slate pages count things out with small icons, and pen numbers land on white tickets.

## At a glance

| | |
|---|---|
| **Good for** | Explaining costs, savings, pricing, loans, budgets, or any trade-off with money in it. YouTube videos from 3 to 8 minutes. |
| **Not good for** | App demos, launch films and stories with no numbers in them. |
| **Best audience** | People who want a money question made simple. |
| **Pros** | Friendly and easy to follow. Every picture is drawn in code, so it costs nothing to change. |
| **Cons** | You need real numbers with a source, and a speaker or a strong voice. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/mint-asphalt
```

Then open and look at every image in `styles/mint-asphalt/reference/` and pull a few frames from `styles/mint-asphalt/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/mint-asphalt/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write what is on screen (presenter, film shot, street, slate page or ticket), with the source of every number. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the graphics timed to it, and soft music under it if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Street, characters, bar, slate pages and tickets | HTML canvas filmed in Chrome, starting from `kit/ma.js` | Required, free |
| The presenter (optional) | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone or webcam, or leave the face out: the street and slate pages carry it |
| Film shots between the talking (optional) | Your own footage | Free stock, such as Pexels |
| Voice | The voice in the presenter footage. For an AI voice, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the font Red Hat Display | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The money question in one sentence, and the real numbers behind it (what comes in, what goes out), each with its source | Presenter footage (1920x1080 or larger), film shots, a logo |

**General vibe:** this style always needs real numbers. Never show made-up figures as if they were real. If I have none, help me find a public source first.

**Does not make:** product demo, promo, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up cost tracker called "Griddlewick". Every number in it is invented. The presenter is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (40 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for every move | Start from this code. Draw my object in place of the cart and the truck; keep the timing and the texture |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video. It packs every move into 40 seconds, so it is much faster than a real video.

Copy the look, not the content: use my story, my object and my numbers, not our lunches.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 25 frames a second. For 9:16, keep the object in the middle, the bar under it and the labels under the bar, with the sky above for one big number.
- **The street.** Mint sky fading to dusty blue, round bushes, a strip of grass, then a dark road. The hedge line sits at 37% of the height and the road starts at 50%.
- **The object.** One thing that stands for the choice, drawn flat with a few soft shades, in the middle of the street. A cartoon person can work in it.
- **Texture.** Soft blotches and fine grain over everything drawn, so the flat shapes look painted. The blotches move with the scene, never on their own.
- **Presenter.** Full frame, wide or closer. Footage exactly as filmed: no colour change, no dark corners, no cut-out.
- **Colours.** Mint sky `#97E2CF`: top of the sky, fading to a dusty blue. Dusty blue `#7FAFCB`: the sky near the hedges. Hedge green `#6BAF7C`: grass strip and bushes. Asphalt `#2C333D`: the road, darker at the bottom. Slate `#465161`: counting pages and ticket pages. Mint `#6BF5C9`: what you keep, thin lines, number chips. Coral `#E9504F`: what it costs, frames, the bad pen number. Pale mint `#D9FBEF`: the first, cheaper vehicle. Cream `#FFE3C4`: counters, stripes and small trim. Deep blue `#1D429A`: under the road. Violet `#5A3FD8`: the words in the white question pill, nothing else.

### On-screen type (set in code)

- **Name line:** Red Hat Display ExtraBold, 72 px. White, on a thin mint line.
- **Number chip:** Red Hat Display Black, 112 px. Dark slate on a mint block, the sentence beside it in white, 56 px.
- **Scene tag:** Red Hat Display Black, 62 px. White, top left, with a small soft shadow. Our own addition.
- **Bar labels:** Red Hat Display ExtraBold, 38 px. In the colour of the part they name.
- **Big number:** Red Hat Display Black, 150 px. White, one per scene at most. Pen numbers can come in pairs.
- **Pen numbers:** Strokes drawn in code, about 150 px tall. Coral for the bad number, green for the good one, dark slate for a plain price.

## Shot types

1. **Presenter with a name line.** Straight to camera. The title sits low on the left on a thin mint line.
2. **Presenter with a number chip.** A closer crop. A mint block holds the number, and one plain sentence sits next to it.
3. **The street.** One vehicle in the middle, the split bar on the road under it.
4. **Under the road.** The camera goes below the surface to show what the choice really rests on.
5. **The counting page.** One small icon per thing, on slate, with a coral frame round the ones that matter.
6. **Tickets.** White paper with a ragged edge, mint rules and pen numbers.

## Motion and pacing

- **A thin line, then a name and a number.** Line: A mint line with a dot at its tip runs in from the left edge in about 0.7 s. Name: The letters rise into place one after another, about 30 a second. Punch-in: A hard cut to a closer crop, no zoom. Chip: A thin mint bar grows, widens into a block with the number, then a second bar wipes the sentence out beside it, about 1.6 s in all. The original puts it over film; ours sits beside the presenter.
- **From a face back to the whole street.** Start: Close on the cartoon person, who blinks, then looks at what they are doing. Pull-back: One smooth move out in about 2.3 s, slow at both ends. Bar: A dot appears on the road and stretches into the split bar in about 0.85 s. Labels: Each label rises in under its own part as the bar passes it.
- **A new vehicle, a new split.** Swap: The old one leaves and the new one is in place in about 1 s, fastest in the middle. Street: In ours the camera slides along the street; in the original the vehicles drive through. Split: The line between mint and coral slides at the same time as the swap. Hold: Everything stands still for 1.5 s or more, so people can read it.
- **What is under the road.** Sink: The camera drops below the road in about 2 s, and the colour turns from mint to deep blue. Costs: In ours, coral crates slide in one after another, each as tall as its cost. Pull-back: In ours, the camera backs out to show the small truck on top of the big stack. Number: One big white number, placed next to what it adds up.
- **Count it out, then draw a line round it.** Icons: They fade in block by block from the left, a new block about every 0.2 s. Frame: A coral line starts at the top middle and runs both ways round, about 1.2 s. Label: It lands in a gap left in the bottom of the frame. Turn: In ours, the last nine turn mint with a small hop: those are the ones you keep.
- **Pen numbers on paper.** Slide: The paper slides in and settles in about 0.6 s; ours drops from a rail, the original comes up from below. Headings: Dark slate type over a thin mint rule, with an empty space left under it. Pen: The number is written stroke by stroke, about 0.8 s for four characters. Compare: In ours, a second ticket drops beside the first with the better number in green.
- **Cuts:** hard cuts between people and graphics. None inside the street: move the camera.
- **Rhythm:** the first cartoon scene comes about 15 seconds in. A graphic scene stays for 10 to 31 seconds and changes in steps as the voice explains it. People and film stretches mostly last 2 to 14 seconds.
- **Presenter and guests:** on screen for about a third of the video.

## Sound

- **Voice:** leads everything. Start each label or number as it is said.
- **Music (optional):** soft, 15 to 20 dB under the voice.
- **Sound effects:** none needed.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the presenter says, and what is on screen. Pick the one object that stands for the choice. For each number, say what you keep, what it costs, and where the figure comes from. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types, or a film shot.
3. **Cost check.** The drawings spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit from my real numbers, with a frame of the presenter in place.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Presenter and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Draw.** Build each scene from the closest one in `kit/ma.js`. Start each label, icon block and pen number on the word it stands for.
8. **Render** each scene with `cap.py`, then join them with ffmpeg and add the voice.
9. **Check** a frame every half second: nothing over the face, no clipped labels, every split adds up.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do give mint and coral one meaning each, and keep it to the end.
- Do pick one object that stands for the choice, and keep it in the middle of the street.
- Do move the split in the bar at the same moment the object changes.
- Do hold every finished graphic for at least a second and a half.
- Do count real things with icons when the number is under about 100.
- Do put the source of the numbers small in the bottom left corner.
- Don't leave the shapes perfectly flat. The paint texture and grain make the style.
- Don't cut inside the cartoon world. Move the camera instead.
- Don't use the pen for words. It is only for money.
- Don't put more than one big typed number on screen at a time.
- Don't cover the presenter's face with a line, a chip or a pill.
- Don't copy the example's story, numbers or name. Copy the look.

## Style values

```yaml
style: Mint Asphalt
format: 16:9
presenter: { full frame, wide then a closer crop, footage as filmed }
street: { sky: "#97E2CF" to "#7FAFCB", clouds: "#C6F0E6", grass: "#6BAF7C", bushes: "#55A45F" and "#3B9472", road: "#3A414C" to "#1B2129", hedge line at 37% of the height, road from 50% }
slate: { "#465161" in the middle to "#2B333D" at the edges }
meaning: { keep: "#6BF5C9", cost: "#E9504F", question pill: white with "#5A3FD8" type and one word underlined in coral }
texture: { soft blotches in soft-light at about 40%, fixed to the scene; fine grain in overlay at 10% }
type:
  all: Red Hat Display      # free, Google Fonts
  tag: { weight: 900, size: 62px at 1080p }
  labels: { weight: 800, size: 38px }
  numbers: { weight: 900, size: 150px }
  pen: strokes drawn in code, round ends, about 16px wide
motion:
  cuts: hard cuts between people and graphics, none inside the street
  letters: { rise 16px and fade, about 30 a second }
  pull-back: { 2.3s, slow at both ends }
  bar: { grows from a dot in 0.85s; the split slides in about 1s }
  swap: { about 1s, motion blur }
  icons: { blocks fade in 0.4s each, 0.2s apart }
  frame: { 1.2s, both ways from the top middle }
  pen: { about 0.8s for four characters }
pacing: { first cartoon: ~15s in, graphic scene: 10-31s, people and film stretches: mostly 2-14s }
sound:
  voice: leads
  music: soft, 15 to 20 dB under the voice
  sfx: none needed
  master: { loudness: -14 LUFS, peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/mint-asphalt/) again and compare: every move in your video matches its clip there.
- Mint always means what you keep and coral always means what it costs.
- Both parts of every bar add up to the whole, and the split is drawn to scale.
- Every number has its source in the bottom left corner, and came from me or that source.
- No line, chip or pill covers the face.
- Every finished graphic stands still for at least a second and a half.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
