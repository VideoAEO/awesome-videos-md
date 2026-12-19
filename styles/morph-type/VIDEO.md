# Morph Type video style

A fast, confident launch teaser told almost entirely in words. Short white lines sit alone on a near-black stage, one at a time, and every key word acts out what it means: "Type it." types itself, "Glitch it." tears sideways, "Sharpen it." resolves from blocks of pixels with a short glow, "Scatter it." flies in letter by letter, "Delete it." drops into a bin. Between the word beats, small glowing product moments flash by (a timeline of coloured bars, a tablet with a poster on it, a dock of app icons, a wall of screens) and the film ends on a price line and a stack of product names in bright gradients. It suits a launch, a feature list or a bundle offer that can be said as a run of verbs.

> **Credit.** This style is inspired by an Apple Creator Studio film by [Apple](https://www.apple.com). All credit for the original video goes to them. This file describes the editing style in our own words. It is not a 1:1 copy of that video, and videos made with it won't be either.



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

This style was drawn from an inspiration video, which is kept here so you can see the look, motion, pace and sound for yourself. `reference/stills/`, `reference/avoid/` and an example made with this prompt come later.

| Folder | What is in it | How to use it |
|--------|---------------|---------------|
| `examples/preview.mp4` | The inspiration video this style was drawn from (30 seconds, 16:9, 736x414, 30 fps, with its own music and sound) | Watch it first, start to end. It is the source of truth for the look, the motion and the pacing |
| `examples/keyframes/` | Six key frames, one per scene: the wall of screens, "Endless creativity.", glowing timeline bars, a tablet with a poster line in a green glow, "Perform it." over hands on pads, a smeared blue word | Check every still and shot you make against them |
| `reference/inspiration/` | Twelve frames across the whole video | The target for colours, light, layout and how much is on screen |
| `reference/frames/` | Six frames with words on screen | The target for type: size, weight, position and how few words there are |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

Copy the look, not the content. The inspiration video belongs to another company: never use its logo, wordmark, product name, lines, screens, footage, music or sounds in my video, and never use its frames as images in my video.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080, with every line centred. For 9:16 (1080x1920), keep the line centred and break it onto two lines if it is wider than 80 percent of the width; product moments sit in the middle third. For 4:5 (1080x1350), the 16:9 layout with lines at about 85 percent of the width. Sizes below are for 1920x1080; scale them to the short side.
- **Stage.** Near-black `#020003` (black with a hint of violet), flat, no texture, no vignette. It is the whole background for almost every shot.
- **Words.** White `#F5F5F7`, one short line at a time, centred, nothing else on screen. Lines are two to four words: a single word ("One", "Endless"), a phrase ("Endless creativity."), or a verb plus "it." ("Prompt it.", "Scrap it."). Each line ends with a full stop.
- **One effect per key word, acting out its meaning.** Typing with a caret, a glitch tear with a red and cyan split, a block-pixel resolve with a short glow, letters scattering into place, a heat-haze smear, a word that turns grey and gets a selection cursor, a word that drops into a bin, a word written in a gradient with a ghost copy behind it. Never two effects on one line, and never the same effect twice in a row.
- **Accent colours.** One or two saturated glows per shot, taken from the brand: an acid green `#7DDC3C`, a violet `#B04CF0`, a warm orange `#F59A3C`, a blue `#3C6CF0`. They appear as a glow behind a word, a gradient inside a word, or a glowing product bar. If I said yes to a site's brand, use its colours instead.
- **Product moments.** Small, centred and glowing on the black: a stack of coloured timeline bars with a soft outer glow, a laptop or tablet screen with a single big word on it, a dock of app icons where one icon is lifted and lit, and once, near the start, a tight wall of a dozen screens that fills the frame for half a second.
- **Close.** The offer line ("Get it for $X/mo.") with the price in the accent colour, then the product names stacked, each with its icon and a bright gradient, then the logo alone.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Inter SemiBold (free, Google Fonts) for every line; it is the closest free match to the tight, neutral grotesque of the inspiration. If I said yes to a site's brand and its font is free, use that.
- **Sizes (1920x1080):** single lines about 120 px; the opening wordmark and the price line about 64 to 72 px; product names on the close about 80 px with their icons at the cap height.
- **Tracking:** slightly tight (about -1 percent). Never all capitals.

## Motion and pacing

- **One beat per line.** A new line or product moment about every 0.8 to 1.5 seconds, and the cuts land on the music's beats. Each word effect plays in the first 0.3 to 0.8 seconds of its beat, then the line holds still until the cut.
- **How the inspiration is timed** (30 seconds; use it as the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 1.7 s | A wordmark morphs letter by letter through other products' logos, then settles on the name |
  | 1.9 to 3.3 s | A wall of a dozen product screens flashes full frame |
  | 3.3 to 6 s | "One" then "Endless" then "Endless creativity." build on the black |
  | 6 to 7 s | A dock of app icons; one icon lifts and lights |
  | 7 to 10 s | A word tears and rebuilds; glowing green and violet timeline bars stack up |
  | 10 to 13 s | "Edit a video." in a violet gradient with a ghost copy; a laptop screen with a big word and a selection box |
  | 13 to 16 s | A tablet with a poster of the line in a green glow; a hand draws on it |
  | 16 to 25 s | The verb run, about one a second: prompt it, perform it, select it, write it, scrap it, move it, upscale it, each with its own effect |
  | 25 to 26 s | A scribbled word smears out in blue |
  | 26 to 30 s | The price line, the product names in gradients, the logo |

- **Hard cuts** between lines, never crossfades. The effect inside a line is the motion.
- **Product moments move a little:** bars slide in from the side in 0.3 seconds, the dock icon lifts 20 px, the tablet tilts a few degrees.
- **The close** holds each card about 1 second and the logo about 1.5 seconds.

## Sound

I could not listen to the inspiration's audio. What is below comes from its loudness peaks matched to the frames. There is no voice in the inspiration: the music and the effects carry it.

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a warm, clear library voice and tell me which. Direct it as dry, confident and quick, one short line per beat, with silence between. By default, ask me whether I want a voice at all: the style works with music only.
- **Music:** one driving electronic track with a hard, steady beat, no vocals. Use `sounds/music.ogg` (84 seconds) unless I ask for a new one. It is loud in this style: with no voice, normalise it to about -16 LUFS; with a voice, about 8 LU under the voice. Every cut lands on a beat.
- **Sound effects:** one per word effect, short and dry, landing on the frame where the effect peaks. In the inspiration the clear peaks are at about 3.3 s (the first word), 4 s, 12 s, 16 s, 18.5 s and 24 s (in the verb run). Use the set in `sounds/`:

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
4. **Sheet.** Render the frame at the peak of each effect, put them on one numbered sheet with the line and effect under each, and three frames from `reference/inspiration/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Beat grid.** Find the music's beats and set every cut on one.
6. **Frames.** Build each beat as a function of time from `kit/morph.py`, at 30 fps. Build product moments in HTML and CSS from my screenshots and icons and composite them onto the black.
7. **Check frames.** Compare the peak frame of each effect with `examples/keyframes/` and `reference/frames/`. Fix any line wider than the safe area, any effect that is unreadable at its end, any colour that is not mine.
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
- Don't copy the inspiration's wordmark, product names, price, icons or lines. Copy the look.

## Checks

Before you call the video done:

- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without the inspiration's names, icons or lines.
- Every line can be read in full for at least 0.4 seconds after its effect ends.
- Every cut lands on a beat of the music.
- Every on-screen word is spelled right, and no line is cut off at the video's size.
- The final file plays from start to end with sound.
