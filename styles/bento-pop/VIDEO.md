# Bento Pop video style

A bright, fast product launch on an electric violet gradient. A key word gets a white highlight pill, slides fly past in depth, the camera dives into an extreme close-up of a slide being edited, a prompt box sends a request and the product builds it, and the finale is a bento grid of rounded UI tiles (lilac, white and lime) springing in, each with one bold verb. It suits a launch or promo for a creative or productivity tool.

## At a glance

| | |
|---|---|
| **Good for** | Launches and promos for creative, design, presentation and productivity tools; product demos of an AI "prompt to result" flow; 15 to 30 second social cuts of the bento finale. |
| **Not good for** | Thought leadership, testimonials, serious or regulated topics, products with no visual output to show. |
| **Best audience** | Marketers, founders, designers, sales and agency teams; people who like bold, modern, playful software brands. |
| **Pros** | Energetic and clear: every feature gets one verb and one tile. The bento grid makes a strong, reusable finale. Built in code around real screens. |
| **Cons** | Needs plenty of real product output (slides, pages, designs) to fill the shots. Fast cuts (about every 2 seconds) take careful timing. Loud violet can clash with some brands (swap it for the brand colour). |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/bento-pop
```

Then open and look at every image in `styles/bento-pop/reference/` and pull a few frames from `styles/bento-pop/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/bento-pop/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Stage, tiles, highlight pills, every word | **Code: HTML and CSS in headless Chrome** (Playwright) for tiles and screens; **Python with Pillow and NumPy** from `kit/bento.py` for the stage and compositing | Required, free |
| Product output (slides, pages, designs) | My own screenshots and exports | Generic slides drawn in code (social short only) |
| Sound effects | The set in `sounds/`: pop, click, whoosh, slide. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or any text-to-speech. Claude gets word timings with Whisper |
| Assembly | ffmpeg, the Manrope font | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, product demo, social short.

| Type | Required assets (how many, what size) | Optional assets |
|---|---|---|
| Promo | 6 to 12 screenshots or exports of what the product makes and of its screens (1600 px wide+); a logo (SVG or transparent PNG); 4 to 6 feature verbs (Edit, Share...) | A screen recording; partner or connector logos; brand colours |
| Product demo | A screenshot of every step, in order (1600 px wide+), and a logo | A screen recording of the flow |
| Social short | None in the general vibe (the bento grid and words with generic tiles). For my own product: 3 to 5 screenshots | Logo |

**General vibe (no screenshots):** a social short can use the bento grid and verbs with generic, unbranded tiles drawn in code. A promo or product demo always needs my real screens and output.

**Does not make:** thought leadership and explainer (it sells features in verbs, it does not argue or teach at length) or testimonial (no faces as speakers). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style (rebuilt in code with our own words and a made-up product (reelnote)). Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (20 s, 16:9, with the style's music and sounds) | Watch it first. Pull a frame every fifth of a second around each move to see the timing |
| `examples/keyframes/` | Six frames from it, one per move: `01` pill line, `02` prompt pill and checklist, `03` extreme close-up, `04` slides in depth, `05` bento board, `06` logo tile | Check every frame you make against them |
| `kit/` | Working drawing code for the signature move (see `kit/README.md`) | Start your frames from it |

The video in `examples/preview.mp4` is the source of truth for the look. The key frames are supporting context: look at them whenever you make or judge a frame. Where a key frame and the video differ, go by the video. The timings in "Motion and pacing" below are the pacing model.

Copy the look, not the content: the example's words and names are made up. Never show another company's product, logo or screens unless they are mine to show.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 (1080x1920) the bento grid becomes two columns and four rows, and slides fill about 90 percent of the width; for 4:5 (1080x1350) use a three by three grid. Sizes below are for 1920x1080.
- **Stage.** An electric violet gradient: deep `#4411B8` to bright `#8A56E8`, with a soft lighter bloom `#BDA8DF`. Some shots switch to a pale lime-to-cream wash `#F1FC9C` to `#F5F4E2` or plain white for close-ups.
- **Highlight pill.** The key word of a line sits in a white rounded pill (violet text `#6126D5`), the other words in white on the violet.
- **Big words.** Manrope ExtraBold 120 to 180 px. On violet: white. Inside tiles: deep violet `#2A0F7A`.
- **Bento grid.** Rounded tiles (28 px corners, 24 px gaps) in lilac `#D9CCFA`, white and lime `#D7F96B`, holding one bold verb each, small UI pieces (toggles, avatars, a play button, a percentage that counts, connector chips), and photos with rounded corners. The grid overflows the frame a little, so it feels bigger than the screen.
- **Slides and output.** My slides or pages as flat cards with thin borders, flying past in depth, or so close that one headline fills the frame with an editing toolbar under it and a cursor selecting a word (the selection is a soft grey-green block).
- **Prompt box.** White with an 8 px corner, attachment chips at the top, a violet send button; a cursor (a black arrow with white outline) presses send. Progress steps appear as a short checklist with a spinner.
- **End.** A prompt box that types "Start with...", a wall of finished slides, the logo on violet with the web address.
- **Words are never drawn by an image model.** Every word is set in code.

### On-screen type (set in code)

- **Font:** Manrope (free on Google Fonts; the closest free match to the style's paid geometric brand font). If I said yes to a site's brand and its font is free, use it. A serif from my own slides can appear inside slides only.
- **Sizes (1920x1080):** highlight lines 96 px Bold; tile verbs 120 to 180 px Bold; prompt text 24 px; checklist 26 px; chip labels 22 px Medium.
- **Typing:** about 35 characters a second with a caret.

## Motion and pacing

- **Hard cuts on the beat,** about every 2 seconds; inside a shot, a constant slow push, pan or fly-through.
- **Tiles spring in** (0 to 106 to 100 percent in about 0.45 seconds), each 0.12 seconds after the last, while the whole grid drifts sideways.
- **How it is timed** (64 seconds; use it as the pacing model):

  | Time | What happens |
  |---|---|
  | 0 to 3 s | A line with a key word in a highlight pill, then the product line with the logo |
  | 3 to 5 s | Slides fly past in depth |
  | 5 to 8 s | Extreme close-up of a slide being edited: a toolbar, a cursor selecting a word |
  | 8 to 12 s | A short claim over a grid of slides; a finished slide in a player |
  | 12 to 14 s | A slide becomes the product lockup on violet |
  | 14 to 17 s | A prompt box with attachment chips; the cursor sends |
  | 17 to 22 s | A progress checklist, then the deck building in the app |
  | 22 to 27 s | Slides changed by small prompt bubbles (rewrite, replace a photo) |
  | 27 to 36 s | A connector logo dropped into the prompt box; a checklist of steps; personalised slides |
  | 36 to 46 s | More slides; a follow-up email drafted in a side panel |
  | 46 to 56 s | The bento grid: tiles spring in round one big verb at a time |
  | 56 to 58 s | A prompt box types the call to action |
  | 58 to 64 s | A wall of finished slides, then the logo and web address |

- **Highlight pills** grow from the word's width in 0.3 seconds.
- **Close-ups** push in slowly (about 3 percent a second) and never shake.

## Sound

Target sound: music only (no voice), about 117 beats a minute, mastered at about -16 LUFS. Many peaks are the track's own accents; the effects on top are short clicks as pills land and the cursor presses, a riser into the product line and low hits on some cuts, about 20 to 25 a minute. Videos made with this style have a voice-over.

- **Voice:** one take for the whole script (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear library voice and tell me which. Get word-level timings with it. Direct it as upbeat and confident, quick but clear, a beat of space after each verb.
- **Music:** one upbeat funky disco-pop track, no vocals, about 120 beats a minute. Use `sounds/music.ogg` (70 seconds) unless I ask for a new one. About 8 LU under the voice; cut on its beat.
- **Sound effects:** on most beats (the style peaks about every half second from 7 to 42 seconds and again from 50 seconds). Use the set in `sounds/` (`pop.ogg`, `click.ogg`, `whoosh.ogg`, `slide.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |---|---|---|
  | Pop | Tiles, chips and pills springing in | "A bright bubbly pop, short" |
  | Click | Cursor clicks, the send button | "A crisp small click" |
  | Whoosh | Slides flying past, the dive into a close-up | "A quick bright whoosh, under half a second" |
  | Slide | A panel or slide sliding in | "A short soft slide, like a card on a table" |

  Put each effect's loudest point exactly on the frame where its moment happens.
- **Mix:** voice normalised to about -16 LUFS. Pop about 20 dB under the voice, click about 20 dB under, whoosh about 16 dB under, slide about 20 dB under. Then the full mix to -14 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken script at about 145 words a minute. Shape: a hook line with one key word (it gets the highlight pill), the product name, one short claim per thing it does, the prompt-to-result story in three or four steps, then a run of feature verbs for the bento finale (one verb each), then the call to action. Keep every fact in the source. Under each line, note in a few words what the shot shows. Show me the script as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the script into shots of 1.5 to 3 seconds and give each one: the voice line, the shot kind (pill line, fly-through, close-up, prompt, build, bento, end), which of my screenshots it uses, the words, and the sounds. Save it as `storyboard.md`.
3. **Cost check.** All code. With my own voice it costs nothing beyond Claude. Tell me the total before spending anything, and offer the free route if it is high.
4. **Screens and pieces.** Build tiles, pills, the prompt box and the checklist in HTML and CSS; set my slides and screens as cards. Compare with `examples/keyframes/`.
5. **Sheet.** Build one frame per shot at the video's size, put them on one numbered sheet with the voice line under each, and three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings. If I recorded it myself or used another tool, get the word timings with Whisper. Snap every cut and every tile to the nearest beat.
7. **Frames.** Render every shot at 30 fps, starting from `kit/bento.py`. Render tiles and screens from HTML as transparent layers and composite them on the stage from the kit.
8. **Check frames.** Before the full render, render single frames at the busiest moments and compare them with `examples/keyframes/` and `examples/preview.mp4`. Fix any tile that overlaps another, any close-up that shakes, any verb too long for its tile.
9. **Sound.** Place the effects from `sounds/` on their moments, add the music, and mix. `sounds/README.md` gives the level for each sound.
10. **Deliver.** One MP4 at the size I chose in stage 1 (1920x1080, 1080x1920 or 1080x1350), 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do give every feature one verb and one tile.
- Do use the highlight pill on exactly one word per line.
- Do cut on the beat.
- Do let the bento grid overflow the frame a little.
- Don't put more than one big verb on screen at a time.
- Don't use more than three tile colours.
- Don't show a screenshot flat and full frame; tilt it, fly it or close in.
- Don't copy another company's logo, wording, screens or product. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/bento-pop/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without another company's logo, names, screens or wording.
- Every cut lands on a beat.
- Tiles never overlap and their corners and gaps are even.
- Every on-screen word is spelled right, and typed words finish before the shot moves on.
- No text is cut off at the video's size, and all of it reads on a phone.
- The voice is clear over the music and the effects for the whole video.
- The final file plays from start to end with sound.
