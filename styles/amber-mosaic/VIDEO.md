# Amber Mosaic video style

Dark, quiet film with one small white line in the middle of the frame. Now and then a picture breaks: a window pops open in the middle of another scene, a shot arrives as big square blocks and sharpens, or bright spots smear into long streaks. Then the blocks take over. On a charcoal grid, flat squares in yellow, orange and red build a pattern, an arrow, word tags, and one pixel icon that falls apart and grows back as something new. Five stripes in the same colours let the final mark down. The style is silent.

## At a glance

| | |
|---|---|
| **Good for** | Explaining why a technical product matters to people, 30 to 90 seconds. |
| **Not good for** | Step-by-step screen tutorials, talking heads, long lists of facts. |
| **Best audience** | Buyers and leaders outside the tech team, on a home page, YouTube or LinkedIn. |
| **Pros** | Starts with people, not tech. Works with your own clips. Free tools only. |
| **Cons** | Needs lifelike shots: your own, or about an hour of Blender rendering without a graphics card. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/amber-mosaic
```

Then open and look at every image in `styles/amber-mosaic/reference/` and pull a few frames from `styles/amber-mosaic/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/amber-mosaic/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6** when it builds the shots in Blender) | Required |
| The film shots | Your own clips, 1080p or better, 3 to 5 seconds each | **Blender** through its Python module (`pip install bpy`), starting from `kit/mill.py` |
| Blocks, smears, icons, wires, words | **Python** with skia-python, OpenCV and NumPy, starting from `kit/mosaic.py` | Required, free |
| Assembly | ffmpeg, the Arimo and JetBrains Mono fonts (in `kit/fonts/`) | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, explainer, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, the human problem it solves in one sentence, a logo or symbol simple enough to redraw in 22 by 22 squares | 4 to 8 video clips (1920 px wide, 3 to 5 s), three or four things the product connects to |
| Explainer | The idea in three sentences: how it is now, what goes wrong, what changes | Video clips, a logo |
| Thought leadership | One idea, cut into 6 to 10 short lines | Video clips, a logo |

**General vibe (no assets):** Claude builds the shots in Blender for a place that fits the subject, and draws a new pixel icon.

**Does not make:** product demo with real screens, tutorial, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up service called "Wefthold" that keeps a weaving mill's know-how. Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (38 s, 16:9, silent) | Watch it first, start to end. Pull every frame through one smear and one block arrival |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moments caught halfway | The target for the window, the patch, the smear, the big blocks, the icon falling apart and the stripes |
| `kit/` | The code for every scene | Start from this code. Change the words, the shots, the pattern and the icon; keep the colours, the block sizes and the timing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my words and my icon, not our moth or our mill.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, keep the line centred and stack the wires scene top to bottom.
- **Stage.** Flat charcoal `#1C1B1D`. Thin grid lines in `#2D2B2E` where a scene needs one.
- **Film shots.** Lifelike and dark. A few warm highlights: a lamp, a machine light, a coloured material. Darken every shot (about 0.65 to 0.95 of its brightness, darker at the edges) until the white line is easy to read. Slow camera drift, shallow focus, a little grain.
- **One line.** 78 px at 1080p, dead centre, two to four words (the closing line on the stage can be longer). Never two lines at once, never in a corner.
- **Fire colours.** Yellow `#FFD21A`, amber `#FFA815`, orange `#FF7D12`, flame `#F54E16`, red `#DA1B0E`. Keep them in that order wherever they sit side by side. Pink `#F793CF` in small touches. Word tags add blue `#3C78E6`, purple `#8A6BC4`, green `#3E9B74` and rose `#D9669F`, in random order, never two alike side by side. The old icon can use a cool colour too, so the change to the warm one is clear. If I gave a brand colour, build five steps around it.
- **Flat blocks.** Square corners, no outline, no shadow, no gradient.
- **Pixel icons.** Drawn on a 22 by 22 grid as text rows in the code. One main icon, plus small one-colour marks on tiles.
- **Wires.** Thin grey lines with square corners, small white squares moving along them.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **All lines:** Arimo Regular (free, Google Fonts). No pixel font.
- **Diagram labels:** JetBrains Mono Regular, 36 to 38 px at 1080p.

## Motion and pacing

- **Words** fade in over 0.2 seconds, sliding about 20 px from the right, 0.3 to 0.5 seconds apart.
- **Window:** a picture pops open in the middle, 0 to 40% of the frame in 0.15 seconds, creeps to about 60%, then snaps to full.
- **Patch:** 40 px blocks grow from the centre and show the next shot for about 0.4 seconds. Then cut.
- **Big blocks:** the next shot starts as 44 px blocks, holds about 0.6 seconds, takes one step at 20 px, then is sharp. Never fade.
- **Smear:** blocks grow to 26 px in 0.15 seconds, then bright runs in each row are sorted into long streaks. 0.4 seconds in all, then cut. A second kind uses 4 px rows for thin lines.
- **Pattern:** rows fill one after another, 0.07 seconds a row. Then one push in over 1.3 seconds.
- **Word tags:** blocks land in random order in half a second, then flip to numbers one by one, 0.26 seconds each.
- **Icon change:** pixels drop out at random over 0.9 seconds, five warm pixels pop up, then the new icon builds from the centre.
- **Name:** starts as 36 px blocks beside the icon and is sharp in 0.5 seconds.
- **Close:** five stripes fall, the camera pulls back in 0.7 seconds, the mark hangs from them, and the stripes shrink into it in 0.4 seconds.
- **Pacing:** film shots 1.5 to 3 seconds, one line spread over two or three shots. Quick pictures about 1 second. 30 to 90 seconds in all.
- **Use each block effect two or three times at most.** The other cuts are plain cuts.

## Sound

None. The example and the style are silent. Do not add music, effects or a voice unless I ask. If I do ask for a voice, let each word appear as it is said and keep everything else as described.

## Build steps

**For the script (stage 2):**

1. **Script.** Three parts: the human problem (film, 3 to 6 short lines), the turn (one line, an arrow, one line), the answer (the icon changes, the name, one last line). Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Give each line two or three shots and mark which cuts use a window, big blocks or a smear. Save it as `storyboard.md`.
3. **Cost check.** This style spends no image or video credits. Say so. If you render shots in Blender, time one frame of each and give me the total.
4. **Shots.** Sort my clips, or build the places in Blender and render one still of each. They must look like real film before you go on. If they don't, fix the light first, then the materials, then add small clutter.
5. **Icon.** Draw it as text rows in `kit/mosaic.py`: the old one, the seed, the new one, and the white mark. Show it large and small.
6. **Sheet.** Render one still per scene, number them, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

7. **Render the shots** (see `kit/README.md`), or cut my clips into numbered frames in the same folders.
8. **Change the words, pattern and icons** in `kit/mosaic.py`, one function per scene, and check a sheet of stills for each.
9. **Join the scenes** with `assemble.py`.
10. **Deliver.** One silent MP4 at the size I chose, 30 fps, H.264. Tell me what it cost.

## Do's and don'ts

- Do keep the film line small and in the exact middle of the frame.
- Do darken every film shot until the white line is easy to read.
- Do hold the big blocks still for half a second before the shot sharpens. That pause is what people remember.
- Do keep the five fire colours in order, from yellow to red, wherever they sit side by side.
- Do let the art change one pixel or one block at a time.
- Do give the film a few warm highlights, so it belongs with the flat art.
- Don't fade between shots. Cut, or break the picture into blocks.
- Don't put two lines of text on a film shot.
- Don't use a pixel font. The art is made of pixels, the words are not.
- Don't add shadows, gloss or gradients to the flat blocks.
- Don't use the block and smear effects on every cut. Two or three times in a film is enough.
- Don't copy the example's moth, mill, words or name. Copy the look.

## Style values

```yaml
style: Amber Mosaic
format: 16:9, 30 fps
colour:
  stage: "#1C1B1D"
  grid: "#2D2B2E"              # 1.5px lines
  text: "#FFF8EA"
  fire: ["#FFD21A", "#FFA815", "#FF7D12", "#F54E16", "#DA1B0E"]   # always in this order
  accent: "#F793CF"            # small touches in the pattern
  word-tags: ["#3C78E6", "#8A6BC4", "#3E9B74", "#D9669F", "#F54E16", "#DA1B0E"]   # random, never two alike side by side
type:
  main: Arimo Regular          # free, Google Fonts
  film-line: 78px at 1080p, centred, one line, 2-4 words
  name: 218px at 1080p
  label: JetBrains Mono, 36-38px at 1080p
film: { look: lifelike and dark, a few warm highlights, shot: 1.5-3s, slow camera drift }
words: { fade: 0.2s, slide: 20px from the right, apart: 0.3-0.5s }
window: { pop: 0 to 40% of the frame in 0.15s, creep to 60%, then snap to full }
patch: { cell: 40px, grows from the centre in 0.4s, then cut }
arrive: { cell: 44px held for 0.6s, one step at 20px, then sharp }
smear: { cell: 26px, bright runs sorted into streaks, 0.4s, then cut }
pattern: { cell: 64x40px, row every 0.07s, push in: 1.3s }
tags: { block height: 80px, flip: 0.26s each, random order }
icons: { grid: 22x22 cells of 16px, change: one pixel at a time over about 0.9s }
name: { starts as 36px blocks, sharp in 0.5s }
close: { five stripes fall, pull back in 0.7s, stripes shrink into the mark in 0.4s }
sound: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/amber-mosaic/) again and compare: every move in your video matches its clip there.
- Every film line is centred, on its own, and easy to read on a phone.
- The film shots look like one film: same darkness, same warmth.
- Big blocks hold still for about half a second before the shot sharpens.
- The five fire colours are in order wherever they sit side by side, and the flat blocks have no shadow or gradient.
- The icon can be recognised at the size of a phone app icon.
- Someone who has not seen it can say what the product does.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every fact about my product came from me.
- The final file plays from start to end.
