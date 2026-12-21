# Glyph Trail video style

A quiet, premium brand film on a deep plum stage. One small serif line sits in the middle with a phrase in red, while tiny glyphs (dots, rings, squares, sparkles) in red, blue, pink and white flow round it: as trails, loops, rings, crossing ribbons, a dot-matrix word, a grid that lights up letter by letter. Frosted prompt bars and pale chart cards tilt in, and the film ends on a cream card with logos. It suits a short brand message or an AI and data announcement.

## At a glance

| | |
|---|---|
| **Good for** | Short brand films and announcements (20 to 45 seconds), thought leadership with one clear line per beat, AI and data messages, explainers in the general vibe. |
| **Not good for** | Product demos (screens are only hinted), testimonials, long videos, fast hype edits. |
| **Best audience** | B2B buyers and leaders: marketing, sales and data teams, enterprise software. Calm, premium taste. |
| **Pros** | Looks expensive with very little: one line and some dots. Everything is drawn in code. The particle trails are a strong, ownable signature. |
| **Cons** | Small type needs a big screen; it can read too quietly on a phone feed. Particle motion takes careful easing to look smooth. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/glyph-trail
```

Then open and look at every image in `styles/glyph-trail/reference/` and pull a few frames from `styles/glyph-trail/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/glyph-trail/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Stage, glyph trails, dot-matrix words, every word | **Code: Python with Pillow and NumPy** from `kit/glyph.py` | Required, free |
| Prompt bars and chart cards | **Code: HTML and CSS in headless Chrome** (Playwright), frosted glass with CSS 3D tilt | Required, free |
| Sound effects | The set in `sounds/`: sparkle, whoosh, tick, send. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or any text-to-speech. Claude gets word timings with Whisper |
| Assembly | ffmpeg, a free serif (Newsreader) and Lexend | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, thought leadership, explainer, social short.

| Type | Required assets (how many, what size) | Optional assets |
|---|---|---|
| Promo | A logo (SVG or transparent PNG); 1 or 2 example prompts or questions people ask the product; one chart's real numbers if a chart is shown | Partner logos for the end card |
| Thought leadership | None: the argument as short lines | Logo |
| Explainer | None: the steps as short lines | Logo |
| Social short | None | Logo |

**General vibe (no screenshots):** every type here already needs no screenshots: prompt bars and charts are generic, drawn in code with my words.

**Does not make:** product demo (it never shows a real screen long enough to teach) or testimonial (no faces). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style (rebuilt in code with our own words and a made-up product (Tessel)). Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (26 s, 16:9, with the style's music and sounds) | Watch it first. Pull a frame every fifth of a second around each move to see the timing |
| `examples/keyframes/` | Six frames from it, one per move: `01` serif line with a red phrase and a glyph mark, `02` glyph trail looping round the line, `03` dot-matrix word, `04` red letter tiles over a ghost grid, `05` nested glyph squares round the answer after a question is sent, `06` glyph ribbons running into a light streak | Check every frame you make against them |
| `kit/` | Working drawing code for the signature move (see `kit/README.md`) | Start your frames from it |

The video in `examples/preview.mp4` is the source of truth for the look. The key frames are supporting context: look at them whenever you make or judge a frame. Where a key frame and the video differ, go by the video. The timings in "Motion and pacing" below are the pacing model.

Copy the look, not the content: the example's words and names are made up. Never show another company's product, logo or screens unless they are mine to show.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 (1080x1920) the line wraps to two lines, trails run top to bottom and rings stay round; for 4:5 (1080x1350) use the 16:9 layout cropped to the middle. Sizes below are for 1920x1080.
- **Stage.** Deep plum `#33001E`, flat, no texture. A faint ghost grid of outlined circles and squares `#4A1030` appears behind some shots.
- **The line.** One short sentence at a time, small, in the middle: a serif (Newsreader or similar) about 44 px, off-white `#F8EEF2`, with the key phrase in red `#FF3A14`. Lines build word by word.
- **Glyphs.** Tiny shapes about 10 to 22 px: filled dots, outlined rings, rounded squares, four-point sparkles, in red `#FF3A14`, blue `#4C7DFF`, pink `#F49AC1` and white. They form trails that loop and swoop, rings round the line, bands along the top and bottom edges, two ribbons that cross, and a field of scattered sparkles.
- **Dot-matrix and tiles.** A key word built from a grid of tiny dots, or spelled letter by letter in red rounded tiles (letters in white serif), lighting up out of the ghost grid.
- **Cards.** Frosted, pale prompt bars (white glass with a blush gradient, a red send button) and pale chart cards with soft red, blue and pink lines, tilted up to about 15 degrees in 3D. They come into focus from a blur.
- **End.** A cream page `#F3F2ED` with the logo in red and, if any, partner logos beside it, divided by a thin line.
- **Words are never drawn by an image model.** Every word is set in code.

### On-screen type (set in code)

- **Font:** Newsreader (free, Google Fonts) or another free text serif for the line and the tile letters; Lexend (free, Google Fonts) for text inside prompt bars and charts, the closest free match to the style's geometric sans.
- **Sizes (1920x1080):** the line 40 to 48 px Regular; tile letters 48 px; prompt text 26 px; chart labels 14 px.
- **Colour:** off-white for the line, red only for the key phrase or word.

## Motion and pacing

- **Soft cuts and dissolves,** a new beat about every 2 to 3 seconds. The glyphs never stop moving; the line holds still.
- **Trails** draw on from a head that eases along its curve; each glyph follows the one ahead by a fixed gap, so the trail reads as one string.
- **How it is timed** (30 seconds; use it as the pacing model):

  | Time | What happens |
  |---|---|
  | 0 to 6 s | The serif line builds word by word, the red phrase last; a few sparkles orbit the logo |
  | 5 to 8 s | An arch of dots with a soft gradient inside, then pale partner cards with halftone gradients |
  | 8 to 10 s | A short line, then a word in dot matrix |
  | 10 to 12 s | A ghost grid lights up red cells; a word spells out in red tiles |
  | 12 to 15 s | A row of glyphs, then a trail loops round the next line; a pale chart card comes into focus |
  | 15 to 20 s | A frosted prompt bar tilts in and types; a ring of dots forms round a line |
  | 20 to 23 s | Dot bands along the top and bottom edges, sparkles round a line |
  | 23 to 26 s | Two dot ribbons cross and become one light streak with a white head that carries the last line |
  | 26 to 30 s | Cream end card with the logo and partner logos |

- **The line** builds word by word, a new word every 0.07 seconds, each fading in and rising about 4 px over 0.15 seconds; the red phrase arrives last after a short hold, bobbing up about 8 px and settling in 0.4 seconds. Words leave one by one, 0.07 seconds apart.
- **Cards** rack focus from a 12 px blur to sharp in about 0.5 seconds while tilting a few degrees.
- **Tiles** pop in one per letter, about 0.035 seconds apart (a seven-letter word in 0.15 seconds).
- **Dot-matrix words** build from a loose cloud of dots in about 0.2 to 0.3 seconds, eased out, then grow about 3% while they hold.
- **Rings** burst out from the middle in about 0.5 seconds, eased out, then keep expanding and turning slowly.

## Sound

Target sound: it is music only (no voice), a calm electronic pulse at about 117 beats a minute, mastered at -15 LUFS. About 21 real effects in 30 seconds stand 9 to 15 dB over the music: a soft low hit on the first word, airy swishes on the red phrase, the glyph moves and each cut, light ticks while a bar types, and one bright chime (about 35 dB over the music) on the end logo. Videos made with this style have a voice-over.

- **Voice:** one take for the whole script (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear library voice and tell me which. Get word-level timings with it. Direct it as calm, assured and unhurried, like a brand film.
- **Music:** one calm, warm electronic bed, soft pulse, no vocals. Use `sounds/music.ogg` (60 seconds) unless I ask for a new one. About 10 LU under the voice.
- **Sound effects:** soft and sparse, on the moments the glyphs do something (in this style the peaks fall every 1 to 2 seconds). Use the set in `sounds/` (`sparkle.ogg`, `whoosh.ogg`, `tick.ogg`, `send.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |---|---|---|
  | Sparkle | Glyphs gathering, a dot-matrix word appearing | "A soft glassy sparkle, very short" |
  | Whoosh | A trail sweeping across, ribbons crossing, the light streak | "A soft airy whoosh, half a second" |
  | Tick | Each tile letter or grid cell lighting up | "A tiny soft tick, dry" |
  | Send | A prompt being sent, the end card | "A short gentle two-note chime" |

  Put each effect's loudest point exactly on the frame where its moment happens.
- **Mix:** voice normalised to about -16 LUFS. Sparkle about 22 dB under the voice, whoosh about 18 dB under, tick about 24 dB under, send about 18 dB under. Then the full mix to -14 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken script at about 120 to 130 words a minute, as a chain of short lines that each hold one idea (6 to 10 words). Shape: the problem in one line, the turn ("now it can"), three or four lines that each build on the last ("every insight...", "every decision..."), then the close. Mark the key phrase in each line (it goes red). Keep every fact in the source. Under each line, note in a few words what the shot shows. Show me the script as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the script into one shot per line, 2 to 3 seconds each, and give each one: the voice line, the red phrase, what the glyphs do (trail, ring, bands, ribbons, grid, dot-matrix word), any card, and the sounds. Save it as `storyboard.md`.
3. **Cost check.** All code. With my own voice it costs nothing beyond Claude. Tell me the total before spending anything, and offer the free route if it is high.
4. **Screens and pieces.** Build prompt bars and chart cards in HTML and CSS (frosted glass, pale gradients, CSS 3D tilt), and the glyph shapes from the kit.
5. **Sheet.** Build one frame per shot at the video's size, put them on one numbered sheet with the voice line under each, and three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings. If I recorded it myself or used another tool, get the word timings with Whisper. Start each line on its first word and let the glyph move peak on the red phrase.
7. **Frames.** Render every shot at 30 fps, starting from `kit/glyph.py`. Draw the stage, glyph trails and the line from the kit; render cards from HTML as transparent layers.
8. **Check frames.** Before the full render, render single frames at the busiest moments and compare them with `examples/keyframes/` and `examples/preview.mp4`. Fix any trail that jumps (glyphs must follow a smooth curve), any glyph that crosses the line of text, any red that is not the key phrase.
9. **Sound.** Place the effects from `sounds/` on their moments, add the music, and mix. `sounds/README.md` gives the level for each sound.
10. **Deliver.** One MP4 at the size I chose in stage 1 (1920x1080, 1080x1920 or 1080x1350), 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep one small line in the middle and let the glyphs do the work.
- Do use red only for the key phrase.
- Do keep glyphs moving smoothly in every shot.
- Don't make the line big or bold; it stays small and calm.
- Don't fill the stage; keep most of it plain plum.
- Don't use photos or real screenshots.
- Don't copy another company's logo, wording, screens or product. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/glyph-trail/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without another company's logo, names, screens or wording.
- Glyph trails are smooth and never cross the words.
- Red is used only for the key phrase or word in each shot.
- Every on-screen word is spelled right, and typed words finish before the shot moves on.
- No text is cut off at the video's size, and all of it reads on a phone.
- The voice is clear over the music and the effects for the whole video.
- The final file plays from start to end with sound.
