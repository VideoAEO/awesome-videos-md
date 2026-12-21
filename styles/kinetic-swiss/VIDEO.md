# Kinetic Swiss video style

A fast, beat-cut motion reel in three colours: near-black, signal red and warm off-white. Each shot is one flat graphic idea (a single huge word, a set of geometric shapes, a dashboard of counting numbers, red blobs that merge, rows of sliding type) framed by a thin technical HUD with a timecode, a chapter counter and a progress ruler. Everything is flat shapes and type, so it is all drawn in code. It suits launches, brand intros, product promos and short punchy points for Shorts, Reels, TikTok and LinkedIn.

## At a glance

| | |
|---|---|
| **Good for** | Beat-cut promos and launch reels, social shorts with one bold message, and short explainers driven by numbers. |
| **Not good for** | Product demos and tutorials (no time to walk through steps), testimonials, and long talking explainers. |
| **Best audience** | Design-aware and tech audiences: startups, agencies, product launches, brand announcements. People who respond to bold graphic design. |
| **Pros** | Everything is drawn in code: no image tool, no generated pictures, nothing to go wrong between shots. Sharp, on-beat and very on-brand. |
| **Cons** | Abstract shapes and type only, so there is little to show the product itself. Needs real figures for any number on screen. Very fast; it suits music-led videos more than long voice-overs. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/kinetic-swiss
```

Then open and look at every image in `styles/kinetic-swiss/reference/` and pull a few frames from `styles/kinetic-swiss/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/kinetic-swiss/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|------------------------------|
| The agent | **Claude** (Claude Code, on the strongest model you have) | Required |
| Images | None. Every shape, number, blob and word is drawn in code with the kit in `kit/` | Not needed |
| Moving clips | None. Every move is done in code | Not needed |
| Sound effects | The set in `sounds/`: tick, glitch, swipe, hit. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`, a driving electronic track. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper. The style also works with no voice at all, as a music-only reel |
| Assembly | ffmpeg, Python with Pillow and NumPy, and three free fonts: Archivo Black, Instrument Serif Italic, JetBrains Mono | Free |

Only Claude and the free tools are required. ElevenLabs makes it sound better; a missing paid tool is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, social short, explainer, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product screenshots or product photos: one per shot that shows the product, two to four in all, PNG or JPG, at least 1080 px on the short side. The real figures for any number shown on a dashboard card (users, hours saved, price) | Logo for the end card (SVG or PNG, transparent background); one brand accent colour to replace the red |
| Social short | None. Every shot is drawn in code | Logo; a social handle for the end card |
| Explainer | None | Logo; the real figures for any number shown on screen |
| Thought leadership | None | Logo; the link to the post the video is drawn from |

Numbers on screen must be real. If a shot counts up to a figure, that figure comes from my content or I send it; never invent one.

**General vibe (no screenshots):** social short, explainer (including tutorials) and thought leadership need no screenshots. Any dashboard or screen shot is drawn in code as a generic, unbranded panel in the style's red, black and off-white, with plain labels and only figures from my content. A promo always needs my real screenshots and figures.

**Does not make:** product demo or testimonial. Shots change every 1.5 to 2.5 seconds on the beat, so there is no time to walk through the steps of a product, and there is no place for a person's face or a long quote. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style (rebuilt in code with our own words and a made-up product, OBLIQ). Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (14 s, 9:16, with the style's music and sounds) | Watch it first. Pull a frame every half second to see how each shot builds and how the cuts land on the beat |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every still and shot you make against them |
| `reference/frames/` | One frame of each shot type, drawn by `kit/draw.py` | What the kit draws before you change anything |
| `examples/storyboard.jpg` | A four-shot sample storyboard drawn with the kit | The target for your storyboard sheet |
| `kit/` | The drawing and render code | Start from this code. Adapt it; do not start from scratch |

The video in `examples/preview.mp4` is the source of truth for the look. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video. The timings in "Motion and pacing" below are the pacing model.

Copy the look, not the content: the example's words and names are made up. Never show another company's product, logo or screens unless they are mine to show.

## Look

- **Frame.** The size I chose in stage 1. Sizes below are for a short side of 1080 px; scale everything by the short side (`Frame.u` in the kit).
  - **9:16 (1080x1920)**, the main shape: the shot fills the middle; big words sit just under the middle on the left margin (7 percent in).
  - **4:5 (1080x1350)**: the same layout, a little tighter; dashboards keep three rows of cards.
  - **16:9 (1920x1080)**: the big word stays on the left third with the type guides running the full width; dashboards put the big card on the left half and the small cards and the chart on the right; shapes and blobs sit in the middle with the serif word on the left.
- **Three stages, one per shot, never mixed in one frame.**
  - Dark: near-black `#131311`, with a faint crosshair grid of small plus signs (`#131311` mixed 25 percent toward white).
  - Red: signal red `#E64026`, which is also the only accent colour in the whole video.
  - Light: warm off-white `#E6E3DA`, with three hairline columns at 6 percent ink.
  Change stage on every shot. The style runs dark, red, light, dark, red, light, dark, red, dark. Never two red shots in a row, and never two light shots in a row.
- **Colour roles.** Ink `#131311` for type and shapes on the red and light stages. Off-white `#F2F0EA` for type on the dark stage, with ghost type in `#3E3E3C`. Red `#E64026` for exactly one thing per shot on the dark and light stages (a dot, a half-disc, a bar, one chart line, a toggle). No gradients except one soft red glow behind the end card. If I said yes to a site's brand, its main colour replaces the red everywhere and its darkest colour can replace the near-black.
- **The HUD**, on top of every shot, in JetBrains Mono at about 22 px, in ink on light and red stages and off-white on dark:
  - thin corner brackets in all four corners, 36 px in from the edge;
  - top left: a series label in capitals (my brand name and the year, like `BRAND '27`); top right: a running timecode `00:00:SS:FF` that counts with the video;
  - bottom left: the chapter counter `02/07 FORM` (current number bright, total dim, then a one-word shot label in capitals). At each new shot the label scrambles through symbols (`+$>=*`) and settles letter by letter in about a quarter of a second; bottom right: a dot and the music's tempo, like `130 BPM`;
  - under them, a ruler with eleven ticks whose red fill grows with the video's progress;
  - the video opens on pure black for about a quarter of a second, then the HUD and the first shot come up together.
  - Shot labels are one word each and read as chapters of one idea, like a contents page: `INIT`, `TYPE`, `FORM`, `SYSTEMS`, `DEPTH`, `INTERFACE`, `FLUID`, `MOTION`. Name them after my script, not these.
- **Shot types.** Each shot is one of these. The kit draws all of them (`kit/draw.py`, `SCENES`):
  - `init` (dark): a huge ghost year or word in grey at the top that slides in from the left, a ring with tick marks drawn round a crosshair, a red dot that drops in from above the frame, bounces once and then pulses on the beat, and a typed status line `> SOMETHING` with a block cursor and a dim mono line under it (`130 BPM · 30 FPS · 1080 × 1920`). Use it to open.
  - `word` (red): one huge word on the left, with two hairlines marking its cap height and baseline across the full width (tiny labels `CAP HEIGHT`, `BASELINE`), a large thin circle on the right, a small kicker above (`VERB 03 / 04`, counting with the words) and a dash caption below. The word changes on every beat: each new word's letters pop in from the middle letter outward, about one frame apart, small, tilted and leaning, and settle with a small overshoot in about 0.3 s. Capitals in Archivo Black; a word in lower case switches to Instrument Serif Italic for contrast. Four words is the usual run.
  - `primitives` (light): a black circle inside a dashed ring, a red half-disc, an outlined triangle, a black diamond, a tall red bar and a small dot grid, with one serif word and a figure caption (`FIG. 02 — ...`).
  - `stats` (light): a dashboard of rounded cards with mono labels, huge Archivo Black numbers that count up, a small bar chart with one red bar, a toggle that flips on, a red line chart that draws itself, and a black pill banner (`● RENDER COMPLETE`) that drops in. Use it for any real figure. In a promo, show product screenshots with the `screen` shot below.
  - `particles` (dark): about 1,200 small dots on a turning sphere, every ninth one red, with two tilted orbit rings and a soft red glow behind. The dots fly in from scattered, hold as a sphere, then in the last third the sphere flattens to a disc and collapses to one red point. Mono stats top left (`PARTICLES 1,200`, `ROT.Y 068.8°`, `STATE SPHERE` then `POINT`, `MORPH 0.99` counting down). One serif word in off-white under it, typing on.
  - `carousel` (red): a ring of ten cards turning in 3D, black, grey and one off-white card at the front, each with one icon (triangle, arch, plus, square, ring, bars, dots, wave), a number and a mono name. It starts small and seen from above, then swings round and comes in close and level. Outlined repeats of one word in Archivo Black scroll across the top and bottom in opposite directions, with mono stats (`CARDS 10`, `PERSPECTIVE 1600PX`, `ROT.Y -108°`).
  - `blobs` (dark): red metaballs that pop in small, drift, merge and split inside faint concentric rings, and end merged into one round red circle; one serif word in off-white types on.
  - `marquee` (red): the frame packed edge to edge with rows of one word, alternating Archivo Black capitals and Instrument Serif lower case, separated by bullets, every other heavy row on a black band in red. Rows slide in opposite directions, and on each beat the rows jump and a band flips colour, with one glitch in the middle.
  - `screen` (light, promo only): one of my product screenshots in a rounded card with a 3 px ink border, a red dot and a mono figure caption above, an optional serif word below. It rises in from below. Never a made-up screen.
  - `end` (dark): the brand name in Archivo Black off-white, each letter rising out of a hidden baseline one after another, then a small red dot, a serif italic line in red under it, a hairline, two columns of tiny mono details and a pill with a red dot and the web address. A soft red glow behind. It ends by fading to black with only the red dot left for a moment.
- **Words are set in code, never drawn by an image tool.**

### On-screen type (set in code)

- **Fonts:** Archivo Black (the heavy capitals and the numbers), Instrument Serif Italic (the soft contrast words), JetBrains Mono (every small label and the HUD). All free.
- **Sizes at 1080 wide:** the big word as large as fits in 86 percent of the width (about 240 px for capitals, 330 px for a serif word); serif words in light and dark shots about 230 px; dashboard numbers 170 px (main card) and 110 px (small cards); mono labels 19 to 22 px; HUD 22 px.
- **Few words at once.** One big word per beat. A dashboard shows labels and numbers, never sentences. The voice carries the sentences; the screen shows the key word.
- **Case:** capitals for heavy words and labels; lower case, often with a full stop (`form.`), for serif words.
- **Brand:** if I said yes to a site's brand and its headline font is free, it replaces Archivo Black. The serif and the mono stay.

## Motion and pacing

Timed frame by frame (it runs at 120 BPM, so one beat is 0.5 seconds):

| Time | Shot | Stage | How it comes in |
|------|------|-------|-----------------|
| 0.0 to 1.5 s | `init` | dark | from black; dot drops, ring draws, status types |
| 1.5 to 3.5 s | `word` (four words, one per beat) | red | hard cut on the downbeat |
| 3.5 to 5.0 s | `primitives` | light | tear: a jagged rising line sweeps up from the bottom left |
| 5.0 to 6.5 s | `particles` | dark | grow: the black circle swells until it fills the frame |
| 6.5 to 8.0 s | `carousel` | red | hard cut |
| 8.0 to 9.5 s | `stats` | light | card: the front card grows to fill the frame and becomes the new stage |
| 9.5 to 11.0 s | `blobs` | dark | steps: a staircase of dark blocks climbs in from the right |
| 11.0 to 13.0 s | `marquee` | red | hard cut |
| 13.0 to 15.0 s | `end` | dark | bars: staggered black bars slide across |

- **Cut on the beat.** Every shot lasts exactly 3 beats, or 4 for the `word` run, the `marquee` and the `end` card. With the included track (about 130 BPM) that is 1.4 or 1.85 seconds. Set the HUD to the real tempo. Line the beats up with the voice so each key word lands on a cut or a word change.
- **Two kinds of change, and the rule for each.** Into a red shot: a hard cut on the beat, with a 2-frame sideways shove. Into a dark or light shot: a 5-frame shape wipe (about 0.17 s) whose last frame lands on the beat. The wipe grows out of something already on screen when it can: a line from the chart, the black circle, the front card. Use each wipe once or twice a video and never the same one twice in a row. `kit/render.py` draws them all (`"in": "tear" | "grow" | "card" | "steps" | "bars" | "cut"`).
- **Inside a shot, motion on every beat.** Something changes on each beat: a new word, a card landing, a number jumping, a row of the marquee flipping, the dot pulsing. Between beats things keep easing: numbers count up (fast at first, settling on the beat), bars grow one after another, the chart line draws with a dot on its tip, the toggle flips on the last beat, the banner drops in on the last beat, shapes ease in from below while the triangle turns, dots gather into the sphere.
- **Entrances:** quick and eased out (cubic), 0.15 to 0.3 seconds. Serif words type on letter by letter at about 8 letters a second, a little blurred while they arrive. Status lines type on at about 25 characters a second with a block cursor.
- **Glitch:** once or twice a video, on a beat: 2 or 3 frames where bands of the picture shift sideways, with the glitch sound.
- **The HUD never cuts.** It stays still while the shots change under it; only the timecode, the chapter counter, the scrambling label and the ruler fill change.
- **Close:** the `end` card comes in with the bars wipe on the strongest beat, with the rise just before and the hit on the cut. The name rises letter by letter, the details follow on the next beat, hold about 2 seconds, then fade to black with the music.

## Sound

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear, confident library voice and tell me which. Direct it as confident and quick, like the voice of a launch trailer, short lines with a beat of air between them. Get word-level timings with it. If I ask for a music-only reel, skip the voice and let the words carry it.
- **Music:** one driving electronic track with a steady kick on every beat. Use `sounds/music.ogg` unless I ask for a new one. Music is louder in this style than most: about 10 LU under the voice, ducked a little more under the voice, with a short fade in and a fade out on the end card. With no voice, it is the main sound, at -15 LUFS.
- **Sound effects:** use the set in `sounds/` (`tick.ogg`, `glitch.ogg`, `swipe.ogg`, `rise.ogg`, `hit.ogg`). In this style the music's kick lands on every beat from the first hard cut, quick typing ticks run under the opening status line, a swish lands on each wipe, and a rising swell leads into a deep hit on the end card:

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|-----------|--------|
  | Tick | Each character group of a typed status line, each number card landing, each word change in a `word` shot (one tick per beat at most) | "A tiny dry digital tick, very short, like a UI counter" |
  | Glitch | The one or two glitch moments; play it two or three times, 60 ms apart, for a stutter | "A very short digital glitch, a burst of bit-crushed static, under a tenth of a second" |
  | Swipe | Every wipe and hard cut between shots, its peak on the cut frame (start it about 0.1 s early) | "A quick sharp swish of air, very short, like a fast hand movement" |
  | Rise | The half second before the end card (and at most one other big reveal) | "A short rising digital swell, half a second, ending sharply" |
  | Hit | The cut to the end card, and at most one other big moment | "A deep sub boom with a short tail, clean, no crackle, about two seconds" |

  Put each effect's loudest point exactly on the frame where the cut or word lands.
- **Mix:** voice normalised to about -15 LUFS. Swipe about 10 dB under the voice, tick about 16 dB under, glitch about 8 dB under, rise about 8 dB under, hit about 6 dB under. Then the full mix to -15 LUFS with a true peak of -1.5 dB. `kit/render.py` does this mix.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken script for the target length, at about 150 words a minute, in short lines of 2 to 7 words, one idea per line. Open on a bold claim, a number or a single word. Keep every fact and figure in the source; never invent a number. Mark the one key word of each line in bold: it becomes the big word on screen. Show me the script as plain text and wait for my yes before step 2.

**For the storyboard (stage 4, after my yes on the script):**

2. **Beat map.** Pick the tempo (the included track is about 130 BPM) and split the script into shots of 3 or 4 beats. For each shot write: the voice line, the shot type from "Look" and its stage colour, how it comes in (hard cut into red, a wipe into dark or light), the big word or numbers, the HUD label, the motion, and which sound lands where. Follow the stage order rule (no two red shots in a row) and open with `init` and close with `end`. Save it as `storyboard.md`.
3. **Assets and cost.** Check that every shot that needs one of my assets has one (see "Video type and assets"). Nothing in this style costs credits except the voice: say what the voice will cost with ElevenLabs, or that the free route costs nothing.
4. **Stills.** Draw one still per shot with `kit/storyboard.py` (a JSON list of shots in, one JPG per shot and a sheet out), at the size I chose. Check every still against "Look" and `examples/keyframes/`: three colours only, one red thing per dark or light shot, the HUD on top, nothing cut off. Fix the drawing code, not the picture.
5. **Sheet.** Show me the sheet (`storyboard.jpg`), with the on-screen words and the voice line under each still, and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings. If I recorded it myself or used another tool, get the word timings with Whisper.
7. **Timeline.** Snap each shot's start to the beat nearest its key word, and write `timeline.json` for `kit/render.py`: size, tempo, series label, voice, music and its start point, the shots with start, end, `in` (the transition), any `glitch` times and arguments, and every sound effect with its time and level.
8. **Check frames.** Before the full render, draw single frames at the busiest moments of each shot and check them against "Look" and "On-screen type". Fix any text that is cut off, overlaps the HUD, or breaks the three-colour rule.
9. **Render.** Run `kit/render.py timeline.json out.mp4`. It draws every frame at 30 fps, adds the cuts and the HUD, and mixes the voice, music and effects.
10. **Deliver.** One MP4 at the size I chose in stage 1, 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep three colours: near-black, red, off-white. Red is the only accent.
- Do cut on the beat, and change stage colour on almost every cut.
- Do keep the HUD on every frame, with a timecode that really counts.
- Do give every shot one flat graphic idea and one big word or number.
- Do use real figures only, from my content or my assets.
- Don't use photos, 3D renders, gradients or textures (one soft glow on the end card is the only exception).
- Don't put sentences on screen. The voice says the sentence; the screen shows the word.
- Don't hold a shot longer than about 2.5 seconds, except the end card.
- Don't let anything sit frozen.
- Don't copy the example's words or product name.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/kinetic-swiss/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video look like the same series as `examples/keyframes/` (without its made-up product) and match "Look" and "On-screen type".
- Every cut lands on a beat of the music, every wipe ends on a beat, and every key word lands with the voice.
- Hard cuts only go into red shots; dark and light shots come in with a wipe.
- Only the three stage colours are used (or my brand's), with one red thing per dark or light shot.
- The HUD is on every frame, its timecode counts, and its ruler fills to the end.
- No two red shots in a row; something moves in every shot.
- Every number on screen comes from my content or my assets.
- No text is cut off at the video's size, and all of it reads on a phone.
- The voice is clear over the music and the effects for the whole video.
- No real logo or screen appears except mine.
- The final file plays from start to end with sound.
