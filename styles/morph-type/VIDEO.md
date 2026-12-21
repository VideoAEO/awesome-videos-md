# Morph Type video style

A fast, confident launch teaser told almost entirely in words. Short white lines sit alone on a near-black stage, one at a time, and every key word acts out what it means: "Type it." types itself, "Glitch it." tears sideways, "Sharpen it." resolves from blocks of pixels with a short glow, "Scatter it." flies in letter by letter, "Delete it." drops into a bin. Between the word beats, small glowing product moments flash by (a timeline of coloured bars, a tablet with a poster on it, a dock of app icons, a wall of screens) and the film ends on a price line and a stack of product names in bright gradients. It suits a launch, a feature list or a bundle offer that can be said as a run of verbs.

## At a glance

| | |
|---|---|
| **Good for** | Launch teasers, feature or bundle announcements, "everything you can do" promos, social cut-downs of a launch, 20 to 45 seconds. Anything that can be said as a list of short verbs. |
| **Not good for** | Step-by-step demos, testimonials, long explainers or arguments. Anything that needs more than about six words on screen at once. |
| **Best audience** | Creators, designers and tech buyers: people who expect a polished, design-led launch. |
| **Pros** | Almost all of it is type drawn in code, so it is cheap, fast and sharp at any size. Each word effect is reusable. The black stage makes any accent colour pop. |
| **Cons** | Lives or dies on the effects: each verb needs its own idea. Few product shots, so it sells a promise more than it shows how the product works. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/morph-type
```

Then open and look at every image in `styles/morph-type/reference/` and pull a few frames from `styles/morph-type/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/morph-type/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Every word and every word effect | **Code: Python with Pillow and NumPy**, starting from `kit/morph.py` (typing, glitch, pixel resolve, scatter), or HTML, CSS and JavaScript in headless Chrome for effects that need real text shaping | Required, free |
| Product moments (timeline bars, a tablet poster, an app dock, a wall of screens) | **Code: HTML and CSS in headless Chrome**, built from my screenshots and app icons, with CSS glow | Required, free |
| The wall of screens in the opening | My own screenshots or screen recordings, tiled in code | Required for a promo (see "Video type and assets") |
| Hands on a device (optional) | **OpenArt** (or a similar image generator) image-to-video, for a hand that taps a pad or draws with a pencil on a black background | Leave hands out. The video loses a little warmth, nothing else |
| Sound effects | The set in `sounds/`: glitch, click, whoosh, rise, key. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings. Optional in this style: the words on screen carry the message | No voice (the default for a teaser), or record it yourself |
| Assembly | ffmpeg, the Inter font | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, social short, explainer, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | 6 to 12 screenshots or short screen recordings of the product (1600 px wide or more) for the wall of screens and the product moments; the app icon or logo (SVG or transparent PNG, 512 px+); the price or offer line if there is one | Icons of each product in a bundle; brand colours (up to four, they become the glows and the gradient names) |
| Social short | None in the general vibe. For my own product: 3 to 5 screenshots, 1080 px+, and a logo | Logo |
| Explainer | None. The verbs carry the idea; product moments become simple generic shapes drawn in code | My own screenshots, a logo |
| Thought leadership | None. A short argument said as a run of punchy lines | A headshot is not used; the style has no faces |

**General vibe (no screenshots):** for an explainer, a thought leadership piece or a social short, the product moments are plain, unbranded shapes built in code (coloured timeline bars, a blank tablet with a poster of the key line, a row of simple rounded icons). A promo always needs my real screenshots and icons.

**Does not make:** product demo (it never shows a full flow step by step) or testimonial (no faces, no quotes). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style (rebuilt in code with our own words and a made-up app bundle, Morrow). Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (18 s, 16:9, with the style's music and sounds) | Watch it first. Pull a frame every fifth of a second around each word effect to see the timing |
| `examples/keyframes/` | Six frames from it, one per move: `01` wordmark morph, `02` phone poster, `03` clips aligning, `04` app dock, `05` verb run, `06` close with the offer line | Check every frame you make against them |
| `kit/` | Working drawing code for the style (see `kit/README.md`) | Start your frames from it |

The video in `examples/preview.mp4` is the source of truth for the look. The key frames are supporting context: look at them whenever you make or judge a frame. Where a key frame and the video differ, go by the video. The timings in "Motion and pacing" below are the pacing model.

Copy the look, not the content: the example's words and names are made up. Never show another company's product, logo or screens unless they are mine to show.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080, with every line centred. For 9:16 (1080x1920), keep the line centred and break it onto two lines if it is wider than 80 percent of the width; product moments sit in the middle third. For 4:5 (1080x1350), the 16:9 layout with lines at about 85 percent of the width. Sizes below are for 1920x1080; scale them to the short side.
- **Stage.** Near-black `#020003` (black with a hint of violet), flat, no texture, no vignette. It is the whole background for almost every shot.
- **Words.** White `#F5F5F7`, one short line at a time, centred, nothing else on screen. Lines are two to four words: a single word ("One", "Endless"), a phrase ("Endless creativity."), or a verb plus "it." ("Prompt it.", "Scrap it."). Each line ends with a full stop.
- **One effect per key word, acting out its meaning.** Typing with a caret that then bends onto a curved path, a scan line that turns blocky pixels sharp with a short glow, letters scattering into place, a word that blurs into focus, a word that turns grey and gets a selection cursor, a word that breaks into bits, a word that drops into a bin, a word written in a gradient with a ghost copy behind it, letters that flicker through colourful glyphs before settling. Never two effects on one line, and never the same effect twice in a row.
- **Accent colours.** One or two saturated glows per shot, taken from the brand: an acid green `#7DDC3C`, a violet `#B04CF0`, a warm orange `#F59A3C`, a blue `#3C6CF0`. They appear as a glow behind a word, a gradient inside a word, or a glowing product bar. If I said yes to a site's brand, use its colours instead.
- **Product moments.** Small, centred and glowing on the black: a stack of coloured timeline bars with a soft outer glow, a laptop or tablet screen with a single big word on it, a dock of app icons where one icon is lifted and lit, and once, near the start, a tight wall of a dozen screens that fills the frame for half a second.
- **Close.** The offer line ("Get it for $X/mo.") with the price in the accent colour, then the product names stacked, each with its icon and a bright gradient, then the logo alone.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Inter SemiBold (free, Google Fonts) for every line; it is the closest free match to the tight, neutral grotesque of the style. If I said yes to a site's brand and its font is free, use that.
- **Sizes (1920x1080):** single lines about 120 px; the opening wordmark and the price line about 64 to 72 px; product names on the close about 80 px with their icons at the cap height.
- **Tracking:** slightly tight (about -1 percent). Never all capitals.

## Motion and pacing

- **One beat per line.** A new line or product moment about every 0.8 to 1.5 seconds, and the cuts land on the music's beats. Each word effect plays in the first 0.3 to 0.8 seconds of its beat, then the line holds still until the cut.
- **How it is timed** (30 seconds; use it as the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 1.6 s | A wordmark morphs: each letter slot flickers through colourful glyphs and icons every frame or two, then the letters settle to white (by 0.9 s) and hold |
  | 1.6 to 3.3 s | A wall of about fourteen product screens fills the frame, with a slow push in |
  | 3.3 to 5.6 s | "One" then "One subscription." then "Endless" then "Endless creativity.", hard swaps with no effect |
  | 5.7 to 7 s | A dock of app icons fans out from the centre, a magnify wave runs across it, one icon lifts and the camera zooms into it |
  | 7 to 9.6 s | "Make a beat." breaks into small white bits that become a glowing drum clip; a new coloured clip slides in under it on each beat |
  | 9.7 to 12 s | "Edit a video." in a violet glow with a ghost copy; a video strip opens between the words |
  | 12 to 16 s | A laptop, then a tablet: the line is set one word at a time inside a thin selection box, the weight flipping while it is set; the background blooms from red to violet to green; a hand reaches in |
  | 16 to 25.6 s | The verb run, about one a second, each with its own effect: a pebble texture that turns to bubbles, pads lit under fingers, a grey word that gets a cursor and a green glow, typing that bends onto a curved path, a bin, scattered letters flying together, a scan line that turns blocky pixels sharp, a word that blurs into focus |
  | 25.7 to 27.3 s | A green stroke wipes; the price line, with the price in a gradient |
  | 27.3 to 28.7 s | The product names roll up a vertical carousel, the centre name large in its own gradient, its neighbours small and dim, one step about every 0.27 s |
  | 28.8 to 30 s | The wordmark morph again, settling on the name |

- **Hard cuts** between lines, never crossfades. The effect inside a line is the motion.
- **Product moments move a little:** bars slide in from the side in 0.3 seconds, the dock icon lifts 20 px, the tablet tilts a few degrees.
- **The close** holds each card about 1 second and the logo about 1.5 seconds.

## Sound

Target sound: no voice, the music and the effects carry it. The music runs at about 120 BPM (one beat every 0.5 s). About 80 short hits a minute stand 9 dB or more over the music; a third of them sit on the music's grid, the rest are effects: short swishes of 0.1 to 0.25 s on most cuts and word effects, a crisp click on a cut and on the paper dropping into the bin, and the loudest sound of all, a glitch burst on the closing wordmark morph. The style is mixed quiet (about -23 LUFS); mix yours to the levels below.

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a warm, clear library voice and tell me which. Direct it as dry, confident and quick, one short line per beat, with silence between. By default, ask me whether I want a voice at all: the style works with music only.
- **Music:** one driving electronic track with a hard, steady beat, no vocals. Use `sounds/music.ogg` (84 seconds) unless I ask for a new one. It is loud in this style: with no voice, normalise it to about -16 LUFS; with a voice, about 8 LU under the voice. Every cut lands on a beat.
- **Sound effects:** one per word effect, short and dry, landing on the frame where the effect peaks. In this style an effect lands on almost every beat, and the closing morph has the strongest hit. Use the set in `sounds/`:

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|-----------|--------|
  | Glitch | The tear effect, the wordmark morph | "A very short digital glitch stutter, dry, 0.2 seconds" |
  | Click | A word turning selected, the dock icon lifting | "A tiny crisp mouse click, dry" |
  | Whoosh | The wall of screens, letters scattering, the smear | "A short, fast air swish, bright" |
  | Rise | The pixel resolve and its glow | "A quick rising digital chirp, upbeat, 0.2 seconds" |
  | Key | Each letter in the typing effect, one key per letter, randomly a few dB apart | "A single soft laptop key press" |

- **Mix:** without a voice, music at -16 LUFS and effects 8 to 12 dB under it. With a voice, voice at -16 LUFS, music 8 LU under, effects 14 to 18 dB under the voice. Full mix to -14 LUFS, true peak -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the on-screen lines first: 15 to 30 lines of two to four words, in the order the film plays, built as: name, one big promise ("Endless creativity."), the product moments, a run of six to ten verbs that each say one thing the product does, the offer, the close. Next to each line, name its effect. If I want a voice, write one short spoken line per beat at about 140 words a minute. Show me the lines as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per beat: the line or product moment, its effect, its length (0.8 to 1.5 s), the accent colour, the sound. Save it as `storyboard.md`. Check that no effect repeats back to back.
3. **Cost check.** Most of it is code and costs nothing. Only hand shots cost image and video credits; say how many and the total, and offer to leave them out.
4. **Sheet.** Render the frame at the peak of each effect, put them on one numbered sheet with the line and effect under each, and three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Beat grid.** Find the music's beats and set every cut on one.
6. **Frames.** Build each beat as a function of time from `kit/morph.py`, at 30 fps. Build product moments in HTML and CSS from my screenshots and icons and composite them onto the black.
7. **Check frames.** Compare the peak frame of each effect with `examples/keyframes/`. Fix any line wider than the safe area, any effect that is unreadable at its end, any colour that is not mine.
8. **Sound.** Place one effect from `sounds/` on each effect peak, add the music, mix as above.
9. **Deliver.** One MP4 at the size I chose in stage 1, 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep one line on a black stage at a time, centred, with lots of space.
- Do give every key word an effect that acts out its meaning, and every line ends still and readable.
- Do cut hard on the beat.
- Do keep accent colours to one or two per shot.
- Don't use crossfades, backgrounds, gradients on the stage or a vignette.
- Don't put more than about six words on screen at once.
- Don't repeat the same effect on two lines in a row.
- Don't copy another brand's wordmark, product names, price, icons or lines. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/morph-type/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`.
- Every line can be read in full for at least 0.4 seconds after its effect ends.
- Every cut lands on a beat of the music.
- Every on-screen word is spelled right, and no line is cut off at the video's size.
- The final file plays from start to end with sound.
