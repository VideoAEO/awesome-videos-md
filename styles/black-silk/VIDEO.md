# Black Silk video style

A dark, tactile launch teaser for software. Black satin folds drift slowly behind everything, catching soft grey highlights, and the product's interface floats over them as dark glass: a huge command bar seen in a macro close-up with its caret blinking, a word typing into it, a list of results, a grid of glossy icons sliding past with one of them framed, a voice input bar with a moving waveform, an assistant listing what it is doing. The camera is always moving, pushing in or sliding across. Then the silk drops away and the film ends on pure black with tiny monospace capitals, two words far apart, switching on the beat: NEW ... FEATURE, NEW ... FEATURE, and finally the name and "coming" with a date. It suits a launch teaser, a new version or a feature drop.

## At a glance

| | |
|---|---|
| **Good for** | Launch teasers, new-version announcements, feature drops, "what's coming" videos for software, especially tools for developers and power users, 25 to 45 seconds. |
| **Not good for** | Bright or friendly brands, tutorials, testimonials, products with no interface, explanations that need more than a few words. |
| **Best audience** | Developers, designers and power users: people who love keyboard-first tools and dark mode. |
| **Pros** | Feels premium and mysterious with very little. The interface pieces and the closing type are built in code, so they are sharp and easy to change. The closing run of feature names is a reusable teaser format. |
| **Cons** | The silk is best generated with an image or video tool; the code version is simpler. Dark interfaces need careful contrast to stay readable on a phone. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/black-silk
```

Then open and look at every image in `styles/black-silk/examples/keyframes/` and pull a few frames from `styles/black-silk/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/black-silk/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| The black satin background | **OpenArt** (or a similar image generator): a still of black satin folds, then image-to-video for a slow drift of the folds | The code satin in `kit/silk.py` (soft diagonal folds, drifting). Simpler highlights, still reads as dark fabric |
| Glass command bar, results, icon grid, voice bar, assistant list and every word | **Code: HTML and CSS in headless Chrome** (real backdrop blur), or Python with Pillow starting from `kit/silk.py` | Required, free |
| Interface content | My own screenshots, rebuilt in code as dark glass so the camera can push in sharply | Required for a promo |
| Sound effects | The set in `sounds/`: typing, tick, whoosh, shimmer. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings. Rarely used in this style | No voice (the default; the style has none) |
| Assembly | ffmpeg, Inter and JetBrains Mono (both free, Google Fonts) | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, social short, product demo.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | 4 to 8 screenshots of the product in dark mode (1600 px wide+), the app icon (512 px+, transparent PNG), the list of 3 to 6 new features with a two-word name each, the launch date or "coming" line | Icons of integrations to show in result lists; a short screen recording of the main interaction |
| Product demo | A dark-mode screenshot or recording of each step (1600 px wide+), the app icon | The real text a user types |
| Social short | None in the general vibe. For my own product: 2 or 3 dark-mode screenshots and the app icon | The feature names |

**General vibe (no screenshots):** a social short can use the general vibe: a plain, unbranded command bar, results list and icon grid built in code with generic labels. A promo or product demo always needs my real dark-mode screens and icon.

**Does not make:** explainer, thought leadership or testimonial (it is a teaser with very few words, and has no faces). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style (rebuilt in code with our own words and a made-up product (Weft, a keyboard-first command bar for team snippets)). Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (22 s, 16:9, with the style's music and a few effects) | Watch it first, start to end: the macro push-ins, the slow silk drift and the beat-switched monospace close are the style |
| `examples/keyframes/` | Six frames from it, one per move: the macro command bar, a typed search with results, numbered steps with checks, the icon grid with a framed tile, the voice bar, the monospace close | Check every still and shot you make against them for darkness, rim, type size and how few the words are |
| `kit/` | Working code (see `kit/README.md`) | Start every frame from it |

The video in `examples/preview.mp4` is the source of truth. Where a key frame and the video differ, go by the video. The timings in this file are the pacing model.

Copy the look, not the content: the example's words and names are made up. Never show another company's product, logo or screens unless they are mine to show.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 (1080x1920), the command bar spans 95 percent of the width in the middle and the camera pushes in less; the closing words stack one above the other. For 4:5 (1080x1350), the 16:9 layout cropped to the middle. Sizes below are for 1920x1080; scale them to the short side.
- **The silk.** Black satin folds filling the frame, mostly pure black with long soft diagonal highlights no brighter than mid grey `#9A9A9A`, slightly out of focus. It always drifts. No colour at all.
- **Dark glass.** Every interface piece is dark glass: the silk blurred behind, tinted near-black `#161618` at about 80 percent, a thin light rim `#5A5A5E`, rounded (the command bar fully round, panels 20 px corners). Text inside is light grey `#C8C8CC`; hints are `#78787C`.
- **Macro push-ins.** The camera often sits so close that the bar runs off the frame and the text is huge (about 135 px), with a shallow depth of field so the far end blurs.
- **Colour.** Only from the product: the app icon, emoji or file icons in a results list, a selected tile's warm orange frame. Everything else is black, white and grey.
- **The ending.** Pure black `#000000`, no silk. Small monospace capitals in near-white (about 38 px) on a huge black page, usually two words far apart on one line (NEW ... VOICE FEATURES), then the name and a date in italic monospace under it, then the app icon alone, small.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Interface:** Inter (free) Regular, light grey, large in close-ups (60 to 120 px), 20 to 28 px in lists.
- **Ending:** JetBrains Mono (free, Google Fonts) Regular, all capitals, 36 to 40 px, letter spacing slightly open; the date line in italic.
- If I said yes to a site's brand and its interface font is free, use that for the interface; keep the monospace ending.

## Motion and pacing

- **Always moving:** slow pushes, slides and rack focus inside each shot; a new shot every 1.5 to 4 seconds; then the ending switches on every beat (about 0.47 seconds in this style, 0.41 seconds with `sounds/music.ogg`).
- **How it is timed** (39 seconds; use it as the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 1 s | Silk alone, drifting |
  | 1 to 3.5 s | Macro push on the command bar; the hint text; the caret blinks |
  | 3.5 to 5.5 s | A word types; a result row appears with its icon |
  | 5.5 to 9 s | A menu of actions, then a hotkey dialog: keys appear one by one |
  | 9 to 11 s | A history list slides up: files, colours, a line of text |
  | 11 to 16 s | A grid of glossy icons slides past; one is framed in orange, then another in white |
  | 16.5 to 20 s | A small mic button grows into a voice bar with a moving waveform |
  | 20 to 26 s | An assistant menu; a chat window; steps listed with integration icons |
  | 26 to 28 s | A small pill: "Checking for updates" with a spinner |
  | 28 to 37 s | Pure black: NEW ... FEATURE, the feature changing on every beat (nine of them), then the two words slide together into the name, then "coming" and the year in italic under it |
  | 37 to 39 s | The app icon alone, small |

- **Typing** at about 8 letters a second (slow and deliberate), caret blinking twice a second.
- **Lists and grids** slide in on a long ease (0.6 seconds) with a slight blur on the move.
- **Cuts** between interface shots are hard or a quick push through; the cut to the black ending is hard and lands on a beat.

## Sound

Target sound: no voice; a dark synth track at about 129 beats a minute, mixed loud (about -13 LUFS); and only four sound effects that stand out above the music: a low hit as the bar appears (0.9 s), low booms on two cuts (3.6 and 8.9 s) and one short swish (8.45 s). The closing words ride the music's beat with no effect of their own.

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a warm, clear library voice and tell me which. Direct it as low, calm and dry. By default, do not use a voice: ask me only if I want one.
- **Music:** one dark, driving synth track with a steady beat (about 145 beats a minute), no vocals. Use `sounds/music.ogg` (75 seconds) unless I ask for a new one. With no voice, about -16 LUFS.
- **Sound effects:** sparse, precise and close. Use the set in `sounds/`:

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|-----------|--------|
  | Typing | Letters typing into the bar (cut to length) | "Slow, close mechanical keyboard typing, deep, dry" |
  | Tick | A result appearing, a tile being framed, each closing word switching | "A tiny glassy tick, short, high" |
  | Whoosh | Grids and lists sliding, push-throughs | "A short dark air swish" |
  | Shimmer | The voice bar opening, the update pill | "A soft electric shimmer, short, dark" |

- **Mix:** effects 14 to 20 dB under the music, and only a few of them (the style has four in 39 seconds); the closing words need no tick, the beat carries them. Full mix to -14 LUFS, true peak -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the film as interface beats plus the closing run: four to seven beats (what types, what appears), then three to five two-word feature names for the ending, then the name and "coming" with a date. Keep every fact from my source. Show it as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per beat: the interface piece, what types or moves, the camera move (push, slide, rack focus), the length, the sound. Save it as `storyboard.md`.
3. **Cost check.** One silk still and one drift clip with an image tool (or the free code silk). Say the total and offer the free route.
4. **Silk.** Generate the still with this prompt, then a slow drift with image-to-video:

   > Black satin fabric folds filling the frame, deep black with long soft diagonal grey highlights, shallow depth of field, slow and elegant, minimal, no colour. No text, no objects, no people.

5. **Sheet.** One frame per beat, numbered, with the move under each, the closing words as their own frames, and three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Frames.** Rebuild my screens as dark glass in HTML and CSS at a high resolution so macro push-ins stay sharp, render at 30 fps over the silk clip (or `kit/silk.py`), and build the ending with `mono_labels` in `kit/silk.py`.
7. **Check frames.** Compare with `examples/keyframes/`: text is readable on a phone in every shot, the rim is thin and even, the ending is pure black.
8. **Sound.** Place the effects from `sounds/`, add the music, mix as above.
9. **Deliver.** One MP4 at the size I chose in stage 1, 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep everything black, white and grey except the product's own icons.
- Do keep the camera moving, close and shallow.
- Do end on pure black with tiny monospace capitals on the beat.
- Don't use colour washes, gradients or glow on the silk.
- Don't put more than one sentence on screen.
- Don't use bright or light-mode screens.
- Don't copy another brand's name, icon, features, lines or integrations. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/black-silk/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without any other brand's name, icon or screens.
- Every interface line reads on a phone (light grey on dark glass, never under about 20 px at 1080p).
- The silk drifts in every silk shot; the ending is pure black.
- Every closing word switch lands on a beat.
- Every on-screen word is spelled right and no text is cut off at the video's size, except where a macro push-in runs it off the edge on purpose.
- The final file plays from start to end with sound.
