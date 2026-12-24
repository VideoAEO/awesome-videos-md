# Fog Capsule video style

A pale grey stage with one black pill-shaped button on it. Small pictures drift past, a note writes itself, and then the button is clicked and swells until it swallows the screen. Inside is one black scene, where a line of words falls flat and becomes a lit blue floor, and dark cards turn round a glowing mark. Back on grey, a switch flips on and opens into a tall panel beside a short list. Pastel tickets fly out, and the logo closes over them as a wipe.

## At a glance

| | |
|---|---|
| **Good for** | Launch films of 30 to 45 seconds for software and AI agents that take over a job people do by hand. |
| **Not good for** | Long tutorials and talking-head videos. |
| **Best audience** | Teams who would buy the product, on a launch post, LinkedIn, X or a home page. |
| **Pros** | Clean, quick and easy to follow, with very few words. Free tools only. |
| **Cons** | Needs a logo with a simple, solid shape for the closing wipe. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/fog-capsule
```

Then open and look at every image in `styles/fog-capsule/reference/` and pull a few frames from `styles/fog-capsule/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/fog-capsule/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write every on-screen word from my content, scene by scene, and show it to me as text. The style is silent, so there is no spoken script unless I ask for a voice. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, silent, as "Build steps" describes. Add a voice or music only if I asked for one. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Every scene | Headless Chrome with Playwright, starting from `kit/scene.html` | Required, free |
| The coloured edge | Python with OpenCV (`kit/lens.py`) | Required, free |
| Assembly | ffmpeg, the DM Sans font (in `kit/fonts/`) | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo with a solid outline (SVG), and one sentence on the job the product takes over | Up to eight small square pictures (600 px or larger) for the wall, and two to four product screenshots cropped to one message, list or calendar |

If there are no pictures, draw simple flat ones in code, as the example does with its record sleeves. Never show made-up numbers as if they were real ones about my product.

**Does not make:** product demo, explainer, thought leadership, social short, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up booking agent for small music venues called "Rovello". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (38 s, 16:9, silent) | Watch it first, start to end. Pull a frame every tenth of a second through each change |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six changes caught halfway | The target for each move |
| `kit/` | The code for every scene | Start from this code. Change the words, pictures, cards and mark; keep the timing and the easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my words, my name, my logo and objects that fit my product.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, stack the panel above the list and break headlines into two rows.
- **Stage.** One flat pale grey, `#E8E8E8`. No texture and no shadow, only a soft blue wash low in the frame behind the note and the list.
- **The pill.** Pure black, fully rounded, with white text. It is the button, the counter behind the number, and the pointed label on the line.
- **The night.** One black scene only. A deep blue floor with a bright edge, text as a glowing outline, dark cards with a scan line, and the mark filled with moving blue and cyan light.
- **Accent.** One strong blue, `#2F73EE`, on the switch and the mark. Use my brand colour there.
- **Panel art.** Flat, bold and slightly blurred, with frosted glass cards on top. Draw it from my product's world.
- **Edge.** Within 50 to 80 px of the border (at 1080p), dark shapes split into a thin orange and blue fringe. The middle stays clean. `kit/lens.py` does it, and it is off during the night and the list.

### On-screen type (set in code)

- **Font:** DM Sans (free, Google Fonts, in `kit/fonts/`).
- **Headlines:** weight 400 or 500, 70 to 96 px at 1080p, ink on grey, centred, three to six words.
- **List:** 66 px at 1080p. The live row is ink, the others 28 percent.
- **Card text:** 20 to 50 px at 1080p. It only has to look real, so never put the message there.

## Motion and pacing

- **Words in:** one at a time, 0.35 seconds each, 0.12 to 0.14 seconds apart.
- **Drifting wall:** two rows slide in opposite directions, fast then slow. The first word blows up and blurs away in 0.7 seconds, and a black pill counts up in its place for 2.5 seconds.
- **One thing:** a picture rises over the wall and takes the middle in 0.3 seconds. Its facts follow 0.12 seconds apart.
- **Note:** a thin line runs into a card. The last words fly in big and blurred, 0.75 seconds each. Then the view pulls back to 55 percent in 0.95 seconds and shows a grid of notes.
- **Pill:** a thin outline draws in 0.7 seconds, black fills it from the middle in 0.45, the click dips it 13 percent. It swells to the edges in 0.4 seconds with an 8 degree tilt, waits 0.2, then covers the corners.
- **Night:** the line of words tips flat in 1.2 seconds and runs away from the camera while a lit edge sweeps over it. Eight cards turn round the mark, then fold into the middle in 0.55 seconds as the next line opens.
- **Way back:** the night shrinks to a rounded card in 0.25 seconds and leaves upwards.
- **Switch:** flips in 0.3 seconds, then widens into the panel in 0.45. The live row changes every 1.5 seconds, and the panel rolls with it.
- **Burst:** tickets fly out from the middle for 1.3 seconds, fast then slow, then drift.
- **Logo wipe:** the logo's own outline starts bigger than the frame and shrinks to size in 0.75 seconds. The letters of the name pop up 0.05 seconds apart.
- **Pacing:** three to nine seconds a scene. Scenes turn into each other, so use hard cuts rarely.

## Sound

None. The example and the style are silent. Do not add music, effects or a voice unless I ask. If I do ask for a voice, let each word appear as it is said and keep everything else as described.

## Build steps

**For the script (stage 2):**

1. **Script.** One line per scene, three to six words each: the job by hand, the button, what the product learns, what it does (three or four list rows), the result, the name. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Objects.** Pick what the wall pictures, the note, the night cards and the closing tickets are in my product's world.
3. **Cost check.** This style spends no image or video credits. Say so.
4. **Stills.** Render one still per scene, plus one halfway through each change.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Render** with the kit (see `kit/README.md`), then add the edge with `lens.py`.
7. **Join** the frames with `assemble.py`.
8. **Deliver.** One silent MP4 at the size I chose, 30 fps, H.264. Tell me what it cost.

## Do's and don'ts

- Do build the film around one plain button, and let its click change the whole frame.
- Do turn each scene into the next one: swell, pull back, tip over, wipe. Cut only when you must.
- Do keep one short line per scene, in the middle, with plenty of grey round it.
- Do let words arrive one at a time.
- Do save black for one scene, so it feels like going somewhere else.
- Do close with your logo's own shape as the wipe.
- Don't fill the grey. The empty space is the look.
- Don't put a second strong colour beside the blue.
- Don't set headlines in bold, or write long sentences.
- Don't make the edge fringe visible in the middle of the frame. It only belongs near the border.
- Don't hold any scene still. Something should always drift a little.
- Don't copy the example's words, name or mark. Copy the look.

## Style values

```yaml
style: Fog Capsule
format: 16:9, 30 fps
colour:
  stage: "#E8E8E8"
  pill: "#000000"
  ink: "#0B0B0C"
  accent: "#2F73EE"          # swap for your brand colour
  haze: "#A9C4F2"            # soft wash behind notes and lists
  night: { stage: "#000000", floor: "#0A2A78", edge: "#3F86FF", glow: ["#0A1CF0", "#23B7FF", "#48F0F5"] }
  tickets: [["#FFDFE6", "#C4174A"], ["#DFF3EF", "#5FB8AA"], ["#FDECCB", "#E79A1C"]]
type:
  font: DM Sans              # free, Google Fonts
  headline: { weight: 400, size: 70-96px at 1080p, words: 3-6 }
  closing-line: { size: 96px at 1080p }
  list: { size: 66px at 1080p, live: ink, rest: 28% }
  card-text: { size: 20-50px at 1080p }
words-in: { fade: 0.35s, gap: 0.12-0.14s }
pill:
  outline: { thin, dashed guides inside, draws in: 0.7s }
  fill: { from the middle: 0.45s }
  click: { dips: 13%, for: 0.1s }
  swell: { reaches the edges: 0.4s, tilt: 8deg, hold: 0.2s, covers the corners: 0.35s }
counter: { pill opens: 0.4s, runs: 2.5s, slows at the end }
note: { words fly in: 0.75s each, gap: 0.12s, from: 3.6x and blurred }
pull-back: { to: 55%, time: 0.95s }
night: { words tip into a floor: 1.2s, ring of cards: 8, logo wipes in: 0.9s }
switch: { flip: 0.3s, opens into panel: 0.45s, row change: every 1.5s }
burst: { fly out: 1.3s, ease-out, then drift }
logo-wipe: { shrink: 0.75s, name: letters 0.05s apart }
lens-edge: { colour split: orange and blue, only within 50-80px of the border at 1080p }
pacing: { scene: 3-9s, hard cuts: few, total: 30-45s }
sound: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/fog-capsule/) again and compare: every move in your video matches its clip there.
- Every headline can be read at phone size, and nothing crosses it.
- The pill covers all four corners before the night begins.
- The logo wipe leaves no scraps of the last scene inside the logo.
- Nothing sits still for more than a second.
- Every picture is one we made or one I have the rights to.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and the final file plays from start to end.
