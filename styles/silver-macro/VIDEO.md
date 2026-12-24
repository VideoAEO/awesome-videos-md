# Silver Macro video style

One physical product, filmed in extreme close-up on a black stage. A single strip light slides over the metal and uncovers it a piece at a time. Hard cuts on the beat jump between the outside and the inside, bold white words and one huge number snap on in capitals, the picture breaks into black and white rings to hide a cut, the parts slide together, and the film ends straight down on the product with lines of light looping round it. Black, silver and white, with one mint glow inside.

## At a glance

| | |
|---|---|
| **Good for** | Launches of physical products, 20 to 45 seconds: devices, tools, audio gear, machined parts. |
| **Not good for** | Software, tutorials, talking-head videos, soft or friendly brands. |
| **Best audience** | Buyers who care about specs, on a launch page, YouTube, X or an event screen. |
| **Pros** | Looks like an expensive product film with free tools: no image or video model, no studio. Works with very few words. |
| **Cons** | The product has to be built in 3D, and rendering is slow: two hours for 25 seconds on a computer with no graphics card. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/silver-macro
```

Then open and look at every image in `styles/silver-macro/reference/` and pull a few frames from `styles/silver-macro/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/silver-macro/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where they differ, follow the example video first, then the page, then this file. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write every on-screen word as a shot list, from my content, and show it to me as text. Add a spoken script only if I asked for a voice. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with on-screen words and music (and a voice only if I asked for one), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6**: it builds the product in 3D, and this style depends on it) | Required |
| The product, the light, the beads, the parts | **Blender** through its Python module (`pip install bpy`), starting from `kit/dial.py` and `kit/shots.py` | Required, free |
| Type, hairlines, ring scan, outline word, lines of light | Google Chrome with **Playwright**, starting from `kit/film.html` | Required, free |
| My real product | A 3D file (STEP, GLB or OBJ) | Clear photos from every side, for simple shapes. A made-up product (general vibe only) |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, or record the script yourself |
| Assembly | ffmpeg, the Outfit and JetBrains Mono fonts | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), a 3D file of the product or 6 to 10 sharp photos (every side, top, bottom, 2000 px wide or more), and 3 to 5 true specs with their numbers | Photos or a 3D file of the inside, a brand accent colour |
| Social short | None in general vibe. For my own product: the same as promo, with 1 or 2 specs | The same |

**General vibe (no product files):** a social short can use a made-up product. Never put made-up specs next to my real product name.

**Does not make:** product demo of software, explainer, testimonial, thought leadership. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up desk dial called the "Orvane D4". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (25 s, 16:9, with the style's music) | Watch it first, start to end. Pull a frame every quarter second, because shots are short |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six changes caught halfway | The target for the letter punch, the ring scan, the number wipe, the negative flash, the outline word and the zoom |
| `kit/` | The code for every scene | Start from this code. Change the product, the words and the shots; keep the light, the timing and the type |

When two of these differ, go by the example video first, then the page, then this file.

Copy the look, not the content: use my product and my words, not our dial.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, turn the macros so the long edge of the product runs up the frame.
- **Stage.** Pure black. No room, no table, no horizon you can read. At most a faint charcoal glow (`#17191A`) behind the product.
- **Light.** One long, thin strip light does the work in each shot, from the side or from behind. A second one may be a quarter as strong. At least half of the product stays black.
- **Metal.** Two finishes that contrast: a fine satin silver and a near-black. Add thin polished edges, because those catch the light. Keep the surface grain very fine.
- **Macro.** 85 to 100 mm, very shallow focus. Show only a part: an edge, the print, the ridges. The viewer should need a second to work out what it is.
- **The bed.** The one wide shot sits the product in thousands of tiny steel beads. When something on the product moves, a ring travels out through them.
- **Inside.** Parts float apart on one axis, then close. The core is the place for colour: a mint light (`#5FE0B0`) that spills on the metal around it. Outside, allow one small mint marker at most.
- **Hairlines.** Corner marks, a small ruler, lines that lead to a part. White, 1.5 px at 1080p, never brighter than the type.
- **Words are never drawn by an image model.** Every word on screen is set in code. Words printed on the product are real 3D shapes.

### On-screen type (set in code)

- **Font:** Outfit (free, Google Fonts), always in capitals. JetBrains Mono (free) for part labels only.
- **Number:** Bold, about 500 px at 1080p, white, off to one side. One short line above it, SemiBold, 58 px.
- **Punch word:** Bold, about 330 px, near the bottom or top edge of a macro.
- **Outline word:** SemiBold, about 620 px, a 2.5 px white line with no fill, behind the product.
- **Title and closing line:** SemiBold, 92 to 112 px, on the empty side of the product.
- **Captions:** SemiBold, 40 to 66 px, spacing 3 to 8 px.
- **Part labels:** JetBrains Mono, 30 px, name and a grey number.

## Motion and pacing

- **Cuts:** hard, on the beat. Bare macros last about 1.7 seconds, shots with type 2 to 4 seconds.
- **Camera:** slow slides and slow pushes only. The one fast camera move is the zoom at the end.
- **Light sweep:** the strip light slides over the part for the whole shot and uncovers the print.
- **Letter punch:** each letter shows as an outline for 0.07 seconds, then fills. The next starts 0.09 seconds later. After the last one, the spacing opens for 1.3 seconds.
- **Captions and titles:** letters appear in random order in about a third of a second. No bounce, no slide.
- **Click:** the moving part jumps on the beat, in about 0.17 seconds, then rests.
- **Ring scan:** the picture breaks into black and white rings, centred on the product, that bend round its light and dark areas. About 0.2 seconds in and 0.17 seconds out. The cut hides in the middle. Two or three per film at most.
- **Number wipe:** left to right in 0.23 seconds with a soft edge, blurred for the first 0.2 seconds.
- **Parts:** labels grow out 0.08 seconds apart, the picture turns negative for 0.17 seconds with glowing outlines, then every layer closes in 0.47 seconds and ends in a flash.
- **Outline word:** letters pop on in random order 0.07 seconds apart, each with a one-frame flicker.
- **Close:** hold a tight view of the top for 0.43 seconds, zoom out in 0.67 seconds with real motion blur, then let dashes of light run along loops round the product. The closing line lands a word at a time, 0.1 seconds apart. Fade to black and show the logo.
- **Pacing:** 10 to 16 shots in 25 seconds (our example has 10). Go back and forth between outside and inside.

## Sound

Music only. It starts at full strength on the first frame.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. With a voice, keep the music about 14 dB quieter than it.
- **Music:** dark, driving electronic, 140 to 190 beats a minute, no quiet intro. Use `sounds/music.ogg` (144 beats a minute, so a beat is 12.5 frames at 30 fps) unless I ask for a new one. Its brighter section starts at 10.0 seconds: put your hardest cut there.
- **Sound effects:** none. The cuts sit on the beat, so the music does the job. If I ask for some, add one airy swish on the biggest cut and stop there.
- **Mix:** about -15 LUFS, true peak -1.5 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** There is little to read, so write it as a shot list: the punch word (one word), the title and three facts, the one big number and its line, the caption for the inside, the outline word, the closing line in two short halves. Every number must come from me. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Beat map.** Give every shot a length in beats, with cuts on whole beats. Save it as `storyboard.md`.
3. **The product.** Build it in Blender from my file or photos, with each part in its own group so the parts can float apart. Render it plainly lit from four sides, put that beside my photos, and fix the shape before lighting anything.
4. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one, and give me the render time: time one frame of each shot and multiply.
5. **Stills.** Render one still per shot at full size with its type on top. If a still looks flat, take light away before adding any.
6. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

7. **Preview.** Render each shot at 640x360 with 8 samples and every fourth frame into its own folder (`r-test/`, not `r/`: the kit skips frames that already exist), and check the moves.
8. **Render** the shots with `kit/dial.py`, then add type and effects with `kit/film.html` and `kit/film.py`. See `kit/README.md`.
9. **Voice,** if there is one, in one take with word timings. Fit the holds to it, still on whole beats.
10. **Join and mix** with `assemble.py`.
11. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do light one edge at a time and let the rest of the product go black.
- Do cut on the beat, and count your shots in beats before you build them.
- Do put the big number over the darkest shot you have.
- Do show the outside, then the inside. The style lives on that switch.
- Do keep the camera slow. Let light, letters and cuts bring the speed.
- Do save the mint for light inside the product and one small marker.
- Don't light the product evenly, like a shop photo.
- Don't add a second accent colour.
- Don't bounce or overshoot the type. It snaps on and stays.
- Don't use the ring scan more than two or three times in a film.
- Don't write sentences. A number and three or four words are enough.
- Don't copy the example's dial, words or name. Copy the look.

## Style values

```yaml
style: Silver Macro
format: 16:9, 30 fps
colour:
  black: "#000000"         # the stage, most of every frame
  charcoal: "#17191A"      # faint glow behind the product
  steel: "#6E7274"         # ridges and beads in half light
  silver: "#C9CCCE"        # metal where the light hits
  white: "#FFFFFF"         # type, hairlines, highlights
  mint: "#5FE0B0"          # light inside the product, and one small marker outside
type:
  font: Outfit             # free, Google Fonts, always in capitals
  number: { weight: 700, size: 500px at 1080p, off to one side }
  punch-word: { weight: 700, size: 330px at 1080p, spacing opens from 6 to 74px }
  outline-word: { weight: 600, size: 620px at 1080p, 2.5px line, no fill, behind the product }
  title: { weight: 600, size: 92-112px at 1080p }
  caption: { weight: 600, size: 40-66px at 1080p, spacing 3-8px }
  label: { font: JetBrains Mono, size: 30px at 1080p, on a hairline }
light: { one hard strip light at a time, world black, it travels across the metal during the shot }
camera: { macro 85-100mm, f/1.1 to f/2, slow slides only }
motion:
  letters: { land one at a time, 0.04-0.09s apart, no bounce }
  word-spacing: { opens for 1.3s after the last letter }
  number-wipe: 0.23s left to right with a soft edge
  ring-scan: { 0.35s in all, black and white rings bend round the picture, hides a cut }
  negative-flash: 0.17s
  parts-close: 0.47s
  zoom-out: 0.67s, macro to the whole product
pacing: { shots: 1.7-4s with type, 1.7s for bare macros, cuts on the beat, total: 20-45s }
sound:
  music: { dark electronic, 140-190 bpm, no quiet intro }
  sfx: none
  master: { loudness: -15 LUFS, true-peak: -1.5dB }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/silver-macro/) again and compare: every move in your video matches its clip there.
- Every cut sits on a beat: list the cut frames and the beat frames side by side.
- The product matches my photos or 3D file in shape, print and proportions.
- At least half of every macro frame is black, and no highlight hides the print.
- The only colour is the light inside the product and, at most, one small marker outside.
- The outline word stays behind the product on every frame.
- Type is in capitals, spelled right, and every number came from me.
- Three frames from your video look like the same series as `examples/keyframes/`.
- The final file plays from start to end with sound.
