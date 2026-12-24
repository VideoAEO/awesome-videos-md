# Lavender Hinge video style

One product floats on a soft lavender stage. A single giant pale word fades up behind it, out of focus. Then the camera goes in close: along the edge as a violet spark runs down it, round the lens, and through the hinge into the picture on the screen, which fills the whole frame before it shrinks back into the product. Words are short, round and white, and they copy what the product does: they slide apart as it opens and thin out when it turns edge-on. The last shot is much brighter, with the products lined up and the text in dark ink.

## At a glance

| | |
|---|---|
| **Good for** | Launching a device, an accessory or a pack that opens, 20 to 35 seconds, where the object is the star. |
| **Not good for** | Tutorials, data stories, talking-head videos. |
| **Best audience** | Buyers and press, on a launch page, YouTube, a social feed or a shop screen. |
| **Pros** | Looks like a premium product ad with free tools: no filming, no image or video model. Easy to recolour for a brand. |
| **Cons** | The product has to be built in 3D, and rendering is slow: about two and a half hours for 19 seconds on a computer with no graphics card. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/lavender-hinge
```

Then open and look at every image in `styles/lavender-hinge/reference/` and pull a few frames from `styles/lavender-hinge/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/lavender-hinge/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6**: it builds the product in 3D, and this style depends on it) | Required |
| The product and the valley | **Blender** through its Python module (`pip install bpy`), starting from `kit/` | Required, free |
| Stage, giant word, text, spark | **Python** with NumPy, SciPy and Pillow, starting from `kit/` | Required, free |
| Your product | A 3D file (GLB, OBJ, STEP or BLEND), or clear photos of the front, back and side with sizes | A made-up product built from `kit/dev.py` (general vibe only) |
| Sound effects | The set in `sounds/`: swish, open, latch. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have |
| Assembly | ffmpeg, the Outfit font | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), and a 3D file or at least 3 clear photos of the product (front, back and side, 2000 px wide or more) with its sizes. If it has a screen: 1 to 3 screenshots (1600 px wide or more). Three facts that are true and can be said in four words | Brand colour, a second product colour, one picture to dive into |
| Social short | Product name and the same photos or 3D file. One fact | A logo |

**General vibe (no assets):** build a made-up product from the kit. Never put my product's name on a made-up object.

**Does not make:** tutorial, product demo, testimonial, thought leadership. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up folding map called the "Tarnly Atlas". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (19 s, 16:9, with the style's music and sounds) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moves caught halfway | The target for the word fading up, the thinning letters, the opening, the dive, the pull-back and the line-up |
| `kit/` | The code for every scene | Start from this code. Change the product, the words, the colours and the picture; keep the camera, the timing and the light |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product and my words, not our folding map and valley.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, stack the text above the product and set the giant word on two lines or turn it on its side.
- **Stage.** One soft lavender with a pool of light (`#CDBEE4`) that falls off to `#8B7CA4` at the corners. No floor, no horizon, no shadow on a wall, no props. Swap the lavender for a pale, slightly grey tint of the brand colour.
- **Product.** Floats. Dark plum metal with rounded edges, lit by large soft panels so clean lines of light run along it. It must hold up in close-up: bevelled edges, real gaps, tiny marks on the ring.
- **Screen.** The warmest, brightest thing in the frame: coral to violet, layered like cut paper. Give it an even, faint reflection only, so it never turns white at a low angle.
- **Giant word.** One word, 3 to 6 letters, edge to edge, behind the product, pale (about 85% white), slightly brighter at the top, a little out of focus. The product covers part of it.
- **Close-ups.** Shallow focus, the product tipped at 25 to 40 degrees across the frame, part of it always out of shot.
- **Inside the picture.** One lifelike scene that shares the stage's colour family (ours is a valley of purple flowers). Start on one flower, end on the whole valley.
- **Bright stage.** The line-up shot only: `#F2E5FF` to `#C4B4DC`, with dark ink text.
- **Hands.** The kind of ad this style comes from often shows real hands. Only use them if I film them. Never make them in 3D or with an image model.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Outfit (free, Google Fonts), one typeface for everything.
- **Giant word:** weight 650, as wide as the frame (about 640 px for four letters at 1080p).
- **Headline:** weight 560, 110 to 130 px at 1080p.
- **Labels:** weight 540, 74 px at 1080p, two to four words.
- **Intro:** weight 520, 62 px at 1080p, two centred lines.
- White on lavender. Ink `#1C0E28` on the bright stage. Sentence case, no full stop in the labels.

## Motion and pacing

- **Turn:** the product starts edge-on with its screen dark and swings to face us in 1.5 seconds, fast then slow. The screen wakes 0.3 seconds in, over 0.4 seconds.
- **Giant word:** fades up at 1.1 seconds over 0.75 seconds, going from very blurred to slightly soft. The intro lines fade out as it arrives.
- **Spark:** one violet glint runs the length of the edge in about 1 second, with a thin streak behind it.
- **Unfold:** the camera pulls back from the close-up while the product turns and opens, all in about 1 second. The giant word fades, and one word slides out from behind each side in 0.6 seconds.
- **Lens swing:** the camera arcs about 95 degrees in 2 seconds, from along the side to nearly square on. The label's two halves slide together over 0.85 seconds with a short glow. Then a fast pull-back.
- **Dive:** 1.2 seconds from above the hinge to inside it, with a roll of about 135 degrees. A five-frame blend at the fastest point. Then the picture fills the frame and the camera inside it pulls back.
- **Pull-back:** about 1.8 seconds until the picture sits on the screen. The headline appears large and shrinks at the same rate as the product.
- **Bold to hairline:** one word drops from weight 560 to 130, a letter every 0.075 seconds, 0.38 seconds each, rising 30 px with a soft glow. The product stops edge-on under the line, like an underline.
- **Line-up:** one product drops in, the other rises, 0.7 seconds with a small overshoot. At 1.35 seconds one spins to its back while the other opens.
- **Never still:** after each move the product or the camera keeps drifting, a few degrees or a few percent.
- **Motion blur** on everything that moves (a 180 degree shutter).
- **Pacing:** shots of 1 to 3.5 seconds, a close-up after most wide shots, cuts on the half beat. 20 to 35 seconds in all.

## Sound

Bright music, and a few small sounds of a real object being handled.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. With a voice, keep the music about 14 dB quieter than it.
- **Music:** light, electronic, about 100 to 110 beats a minute, with one clear drop. Use `sounds/music.ogg` unless I ask for a new one. Land the drop on the moment the product opens.
- **Sound effects:**

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Swish | The tip to edge-on, the dive, the products arriving | "A short soft cloth swish, close, dry" |
  | Open | The product opening | "A hardback book opening, one crisp soft crack, close, dry" |
  | Latch | The moment it lands flat, or lands in place | "A tiny metal latch closing, dry" |

- **Mix:** about -14 LUFS, true peak -1.5 dB or lower. The levels used are in `kit/assemble.py`.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: a two-line intro, one giant word, one word for each side of the open product, a label for the close-up, a headline for the picture, one line with a word that can thin out, and two short closing lines. Every claim must come from me. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Build the product.** From my 3D file, or model it from my photos. Render it from the front, back, side and one close-up, put my photos next to it, and fix what differs before you go on.
3. **Shot list.** For each shot: the start and end camera, what the product does, the words. Save it as `storyboard.md`.
4. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one, and give me the render time: time one frame of each shot and multiply.
5. **Stills.** Render one still per shot at full size, on the stage and with its words.
6. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

7. **Preview the moves.** Render every shot small (`PCT=38 SPP=12`), join them with the music, and fix timing and framing first.
8. **Render** each shot with the kit (see `kit/README.md`).
9. **Voice,** if there is one, in one take with word timings. Fit the holds to it.
10. **Join and mix** with `assemble.py`. Line the drop up with the opening.
11. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do keep the stage empty: soft light, no floor, no props.
- Do pick one giant word and let the product cover part of it.
- Do follow every wide shot with a close-up.
- Do make the screen the warmest thing in the frame.
- Do let the words copy the product: thin for thin, sliding apart as it opens.
- Do go bright for the last shot, so it feels like an arrival.
- Don't put the giant word in front of the product, or make it fully white.
- Don't use more than four words in a label.
- Don't repeat the spark.
- Don't let the product sit completely still.
- Don't put a whoosh on every cut. A few small, real sounds are enough.
- Don't copy the example's folding map, words or name. Copy the look.

## Style values

```yaml
style: Lavender Hinge
format: 16:9, 30 fps
colour:
  stage: { light: "#CDBEE4", edge: "#8B7CA4" }     # one soft pool of light, no floor, no horizon
  stage-bright: { light: "#F2E5FF", edge: "#C4B4DC" } # line-up shot only
  body: "#2E1B36"
  body-second: "#A99BC8"
  screen: ["#F5A98F", "#E67A9C", "#8A4AAE"]        # coral to violet
  spark: "#CD8CFF"         # one glint, once
  words: "#FFFFFF"
  ink: "#1C0E28"           # words on the bright stage
  end-card: "#1B0D24"
type:
  font: Outfit             # free, Google Fonts
  giant-word: { weight: 650, size: 640px at 1080p, one word, full width, behind the product, soft focus }
  headline: { weight: 560, size: 110-130px at 1080p }
  label: { weight: 540, size: 74px at 1080p, 2-4 words }
  intro: { weight: 520, size: 62px at 1080p, 2 lines }
moves:
  turn: { time: 1.5s, spine first, screen wakes at 0.3s }
  giant-word: { fades up at 1.1s, over 0.75s, blur to soft focus }
  spark: { runs down the edge in under 1s }
  unfold: { close-up to flat in 1.0s, words slide out from behind in 0.6s }
  bold-to-hairline: { 0.38s a letter, 0.075s apart, rises 30px }
  dive: { 1.2s through the hinge, 0.17s blend, then a 1.8s pull-back }
  line-up: { drop and rise in 0.7s, small overshoot, spin at 1.35s }
camera: { motion-blur: 180 degree shutter, slow push-in on every hold }
pacing: { shots: 1-3.5s, cuts: on the half beat, total: 20-35s }
sound:
  music: { bright electronic, about 103 bpm, drop lands on the unfold }
  sfx: [cloth swish, book opening, small latch]
  per-minute: about 20
  master: { loudness: -14 LUFS, true-peak: -1.5dB }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/lavender-hinge/) again and compare: every move in your video matches its clip there.
- The giant word can be read, but your eye goes to the product first.
- No screen turns white at a low angle, and no light panel shows as a hard stripe on the body.
- Close-ups hold up: no flat edges, no parts passing through each other.
- The picture in the dive and the picture on the screen are the same one, and the join can't be seen at normal speed.
- The drop in the music lands as the product opens.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every fact about my product came from me.
- The final file plays from start to end with sound.
