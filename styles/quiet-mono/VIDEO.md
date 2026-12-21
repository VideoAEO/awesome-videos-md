# Quiet Mono video style

A minimal, almost silent-feeling launch in black and white. Small text sits alone in the middle of a near-white page with a faint grid, and the video tells its story by changing one word at a time: a word types, swaps, turns into a sound wave, gains a tiny app icon, or a row of labels scrolls past like a ticker. A black circle grows from the centre to flip the page to black with a dot grid. No colour at all. It suits a confident, understated launch or a one-idea message.

## At a glance

| | |
|---|---|
| **Good for** | Understated launches and teasers, thought leadership built on one idea, social shorts with a clear line, explainers that build a list one word at a time ("every review, every ticket..."). |
| **Not good for** | Product demos and screen walkthroughs, testimonials, loud or playful brands, anything that needs colour. |
| **Best audience** | Design-aware B2B buyers, founders and tech audiences; brands that want to feel premium and calm. |
| **Pros** | Cheapest style to make: type, a grid and a circle. Very readable. Reads as confident and expensive. Works at any length from 10 to 60 seconds. |
| **Cons** | Quiet type can feel too calm on a busy feed. With so little on screen, timing and sound must be exact. No room for product screens beyond a glimpse. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/quiet-mono
```

Then open the key frames in `styles/quiet-mono/examples/keyframes/` and pull a few frames from `styles/quiet-mono/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/quiet-mono/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|---|---|---|
| The agent | **Claude** (Claude Code, on the strongest model you have) | Required |
| Page, grid, words, circle wipe, ticker, wave | **Code: Python with Pillow and NumPy** from `kit/quiet.py` (or HTML and CSS in headless Chrome) | Required, free |
| Sound effects | The set in `sounds/`: tick, wipe, bong. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or any text-to-speech. Claude gets word timings with Whisper |
| Assembly | ffmpeg, the Inter font | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo (teaser), thought leadership, social short, explainer.

| Type | Required assets (how many, what size) | Optional assets |
|---|---|---|
| Promo (teaser) | A logo (SVG or transparent PNG, it is shown in black or white); one screenshot (1600 px wide+) of the main screen for the opening glimpse | Small icons of the tools or sources the product works with (for the inline icon beats) |
| Thought leadership | None: the argument as short lines | Logo |
| Social short | None | Logo |
| Explainer | None: the list or steps as short lines | Logo |

**General vibe (no screenshots):** every type except a promo needs no screenshots; even a promo shows only one quiet glimpse of a screen, faded to near white.

**Does not make:** product demo (it shows almost no screens) or testimonial (no faces or quotes). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style (rebuilt in code with our own words and a made-up product, Wenlo). Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (26 s, 16:9, 720p, with the style's music and no effects) | Watch it first, start to end. Pull a frame every half second to see how each line builds and how the swaps land |
| `examples/keyframes/` | Six frames from it, one per shot type: `01` screen glimpse, `02` black page after the wipe, `03` sound-wave bars, `04` icon inside a line, `05` ticker, `06` grey completion | Check every frame you make against them |
| `kit/` | The drawing code | Start from this code. Adapt it; do not start from scratch |

The video in `examples/preview.mp4` is the source of truth for the look. The key frames are supporting context: look at them whenever you make or judge a frame. Where a key frame and the video differ, go by the video. The timings in "Motion and pacing" below are the pacing model.

Copy the look, not the content: the example's words and names are made up. Never show another company's product, logo or screens unless they are mine to show.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 (1080x1920) and 4:5 (1080x1350) keep the same centred text and grid; nothing else changes. Sizes below are for 1920x1080.
- **Pages.** Near white `#FBFBFB` with a faint square grid `#E6E6E9` (about 88 px cells) or no grid at all; and black `#0F1013` with a fine dot grid `#3A3C42` (one small dot every 90 px). Nothing else: no colour, no gradient, no texture.
- **Text.** Centred and calm, never shouty: Inter Medium about 72 px (64 to 76 px), ink `#111214` on white, `#F0F0F2` on black. One short line at a time on a lot of empty page. A second part of a line can sit in grey `#7C7D84` as a rotating completion ("Ask X why churn rose / to draft the reply ..."). A waiting word ("Hold on.") is larger, about 100 px, in the grey.
- **Word changes.** A word in the line turns into something: vertical sound-wave bars, a tiny rounded app icon (24 px, black with a white glyph), or another word. The rest of the line never moves.
- **Ticker.** A row of short data labels (about 60 px) over a ruler of tiny tick marks scrolls sideways across the middle, past the frame edges; the label passing the centre gets a tall dark tick.
- **Stacks.** Faint grey layered slabs `#E5E6E8` rising under a line like steps, for "every one of these" moments.
- **Screen glimpse.** Once, at the start: a product screen at about 15 percent strength, almost white, typing a question.
- **End.** The logo, black on white, centred, with a tiny web address under it.
- **Words are never drawn by an image model.** Every word is set in code.

### On-screen type (set in code)

- **Font:** Inter (free), Medium for lines, Regular for completions and the web address. If I said yes to a site's brand and its font is a free grotesk, use it.
- **Sizes (1920x1080):** lines about 72 px; completions the same size in grey; the waiting word about 100 px; ticker labels about 60 px; web address about 26 px.
- **Typing:** about 14 characters a second, a thin caret that blinks between words.

## Motion and pacing

- **Slow and still.** A beat every 2 to 4 seconds. Lines never zoom or shake; a changing word slides a short way up or down (about 30 px in 0.25 s) while the rest of the line only re-centres. Two camera moves are allowed: a slow push in on the opening screen, and one eased pan down through the grid (about 1.2 s) to bring in the next line.
- **Circle wipe:** the waiting word shrinks away to a single dot, and the dot grows into a black circle that covers the frame in about 0.45 seconds, speeding up as it grows (ease in). The dot grid then fades in over about a second. Back to white is a quick panel wiping up from the bottom (about 0.2 s).
- **How it is timed** (47 seconds; use it as the pacing model):

  | Time | What happens |
  |---|---|
  | 0 to 6 s | A faint screen fades in, a greeting, a question types into its box and sends |
  | 6 to 7 s | A grey waiting word alone in the middle |
  | 7 to 10 s | The black circle wipe; a short line on the black dot grid |
  | 10 to 12 s | White page: a short line with grey slabs rising under it |
  | 12 to 16 s | The last word of the line turns into sound-wave bars, then into another word with a tiny app icon inside the line |
  | 16 to 20 s | The line retypes with a new last word |
  | 20 to 28 s | A short lead-in, then a ticker of labels scrolls across the middle |
  | 28 to 33 s | Black page: the big idea in one line, then its name |
  | 33 to 42 s | White page: a line with a grey completion that changes every 0.6 seconds, then every 0.3 |
  | 42 to 47 s | The closing line, then the logo and web address |

- **Swaps** slide the changing word in from just above or below over about 0.25 seconds; the sound-wave bars sweep in across the word in about 0.4 seconds, move for about a second, then flatten to dots before the next word arrives. An app icon opens a gap in the line, grows from a dot into a rounded tile in about 0.25 seconds, and changes glyph every 0.6 to 0.7 seconds.
- **The ticker** moves at a steady speed, about 450 to 560 px a second at 1920 wide (the style speeds up a little as it goes), never easing in or out.
- **Completions** swap as hard cuts, every 0.6 seconds at first, then every 0.3 seconds, so the list feels endless.

## Sound

Target sound: it has no voice-over, only a soft music bed (about -15 LUFS) and about 18 quiet effects, almost all in the first 20 seconds (typing clicks, soft swishes on the screen and the wipe, a short rising run on the sound wave). After that the music carries it alone. Videos made with this style usually add a voice-over.

- **Voice:** one take for the whole script (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear library voice and tell me which. Get word-level timings with it. Direct it as calm, low and confident, with real pauses between lines. Fewer words than usual: let the silence work.
- **Music:** one soft, airy ambient loop, no beat to speak of, no vocals. Use `sounds/music.ogg` (70 seconds) unless I ask for a new one. Low: about 14 LU under the voice.
- **Sound effects:** very few: one every 2 to 4 seconds, only on the wipes, swaps and the logo (the style has about 18 soft effects in 47 seconds, most of them early; our example uses none, only the music, which also works). Use the set in `sounds/` (`tick.ogg`, `wipe.ogg`, `bong.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |---|---|---|
  | Tick | A word swapping, an icon appearing, each ticker label passing the centre | "A very soft dry tick" |
  | Wipe | The circle wipe to black or back | "A low soft whoosh, half a second" |
  | Bong | The logo at the end | "A single soft low bell tone" |

  Put each effect's loudest point exactly on the frame where its moment happens.
- **Mix:** voice normalised to about -16 LUFS. Tick about 24 dB under the voice, wipe about 18 dB under, bong about 16 dB under. Then the full mix to -14 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken script at about 110 to 120 words a minute, with pauses. Shape: a quiet opening question, one big idea, a list that builds ("every review, every ticket, every call...") where each item is one word change on screen, the name of the idea, three or four "ask it to..." completions, then the call to action. Mark the one word that changes in each line. Keep every fact in the source. Under each line, note in a few words what the shot shows. Show me the script as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the script into beats of 2 to 4 seconds and give each one: the voice line, the page (white, white with grid, black with dots), the line on screen, what changes (type, swap, wave, icon, ticker, wipe), and the sounds. Save it as `storyboard.md`.
3. **Cost check.** All code. With my own voice it costs nothing beyond Claude. Tell me the total before spending anything, and offer the free route if it is high.
4. **Screens and pieces.** Draw the pages, grid, wipe, waves and ticker from the kit; set every line in Inter at its exact size. Compare with `examples/keyframes/`.
5. **Sheet.** Build one frame per shot at the video's size, put them on one numbered sheet with the voice line under each, and three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings. If I recorded it myself or used another tool, get the word timings with Whisper. Start each change on the word the voice says.
7. **Frames.** Render every shot at 30 fps, starting from `kit/quiet.py`. Render everything from the kit at the video's size; keep all text in exactly the same place between beats.
8. **Check frames.** Before the full render, render single frames at the busiest moments and compare them with `examples/keyframes/`. Fix any text that moves when only one word should change, any colour that crept in, any grid that is too strong.
9. **Sound.** Place the effects from `sounds/` on their moments, add the music, and mix. `sounds/README.md` gives the level for each sound.
10. **Deliver.** One MP4 at the size I chose in stage 1 (1920x1080, 1080x1920 or 1080x1350), 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep one small line in the middle.
- Do change one word at a time.
- Do use only black, white and greys.
- Do let the silence and the pauses breathe.
- Don't use colour, gradients or shadows.
- Don't make the text big; it stays small.
- Don't add motion for its own sake: no zooms, no shakes, no slides.
- Don't copy another company's logo, wording, screens or product. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/quiet-mono/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without another company's logo, names, screens or wording.
- There is no colour anywhere in the video.
- Text that is not changing stays pixel-still between beats.
- Every on-screen word is spelled right, and typed words finish before the shot moves on.
- No text is cut off at the video's size, and all of it reads on a phone.
- The voice is clear over the music and the effects for the whole video.
- The final file plays from start to end with sound.
