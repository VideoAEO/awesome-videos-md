# Sunset Grain video style

A warm, playful launch film. A cream page and big grainy gradients the colour of a sunset (orange, hot pink, violet, electric blue) that swell up from an edge, fill soft shapes (a heart, a star, a ring, a cloud, a pill) and sit behind huge soft-gradient words. Glossy pink bubbles, a counter that runs up beside a glowing line, and the product's screens floating inside a glowing halo frame. Black pages with the same glow break it up. It suits a launch or promo with an optimistic, consumer-friendly voice.

## At a glance

| | |
|---|---|
| **Good for** | Launches, big announcements and brand promos with energy; social shorts; thought-leadership hooks built on one bold claim and a number; explainers in the general vibe. |
| **Not good for** | Serious or regulated topics (law, finance, health), testimonials, long product walkthroughs. |
| **Best audience** | Builders, creators, startups and consumer tech audiences; anyone who likes bold, colourful, friendly brands. |
| **Pros** | Instantly warm and eye-catching. Gradients and grain are drawn in code, so they are cheap to change and on brand. One look stretches from a 10 second short to a 90 second launch. |
| **Cons** | Loud colour can fight a brand with a cool or muted palette. Grain must be kept visible at the final bitrate (it can turn to mush). Glossy 3D bubbles look best with Blender. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/sunset-grain
```

Then look at every key frame in `styles/sunset-grain/examples/keyframes/` and pull a few frames from `styles/sunset-grain/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/sunset-grain/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Grainy gradients, shapes, big words, counters | **Code: Python with Pillow and NumPy** from `kit/sunset.py` | Required, free |
| Product screens and halo frames | **Code: HTML and CSS in headless Chrome** (Playwright), around my screenshots | Required, free |
| Glossy 3D bubbles and shapes | **Blender**, for the field of glossy pink spheres and the puffy 3D shapes (one material, exact lighting, identical in every shot) | Shaded circles in code with a soft highlight. Flatter, still reads |
| Sound effects | The set in `sounds/`: click, pop, whoosh, chime, morph. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or any text-to-speech. Claude gets word timings with Whisper |
| Assembly | ffmpeg, the Inter font | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, social short, thought leadership, explainer.

| Type | Required assets (how many, what size) | Optional assets |
|---|---|---|
| Promo | 3 to 6 product screenshots or screen recordings (1600 px wide+), one per screen shot; a logo (SVG or transparent PNG) | One real number for the counter (users, things built); brand colours |
| Social short | None in the general vibe. For my own product: 1 or 2 screenshots (1080 px+) | Logo, one number |
| Thought leadership | None: the claim and the points in words | Logo, one number with its source |
| Explainer | None in the general vibe | My own screenshots if I want to show my product |

**General vibe (no screenshots):** social short, thought leadership and explainer need no screenshots: the gradients, shapes, words and counters carry them, and any screen is a generic unbranded card in code. A promo always needs my real screens, shown inside the glowing halo frame.

**Does not make:** product demo (the halo frame shows a screen, but the style moves too fast and too loudly to teach steps) or testimonial (no faces or quotes). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style (rebuilt in code with our own words and a made-up product (glowpost)). Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (20 s, 16:9, with the style's music and sounds) | Watch it first. Pull a frame every fifth of a second around each move to see the timing |
| `examples/keyframes/` | Six frames from it, one per move | Check every frame you make against them |
| `kit/` | Working drawing code for the signature move (see `kit/README.md`) | Start your frames from it |

The video in `examples/preview.mp4` is the source of truth for the look. The key frames are supporting context: look at them whenever you make or judge a frame. Where a key frame and the video differ, go by the video. The timings in "Motion and pacing" below are the pacing model.

Copy the look, not the content: the example's words and names are made up. Never show another company's product, logo or screens unless they are mine to show.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 (1080x1920) the gradients rise from the bottom edge, words stack on two lines in the middle third and the halo frame holds a phone-shaped crop; for 4:5 (1080x1350) use the 16:9 layout cropped to the middle. Sizes below are for 1920x1080.
- **Page.** Warm cream `#F6F1EA`. About a third of the shots are black `#000000` instead, with the same glow.
- **Grainy gradients.** The hero. Big soft ellipses and shapes that swell in from an edge: orange `#FF4A1C` in the core, hot pink `#FF2E88`, violet `#B45CFF`, electric blue `#3D6BFF` at the rim, fading into the cream. Visible film grain over all of it (noise of about 5 percent). The gradient also fills shapes: a heart, a four-point star, a ring target, a puffy cloud, a pill.
- **Glossy bubbles.** A field of round glossy spheres in pink to orange, soft highlights, on cream; they shrink to one dot or grow to fill the frame.
- **Big words.** One or two words at a time, Inter Display Bold, 180 to 260 px: white on the gradient, or a soft vertical gradient (light top, warm bottom) on cream, sometimes with a slight blur on their lower edge. Short lines in 56 px Medium, dark grey `#2B2B2B` on cream.
- **Counters.** A big number in dark grey Bold Italic counting up beside a glowing gradient line with a white dot at its tip.
- **Code glyph moments.** A sentence in small dark type where a word turns into code glyphs (`#`, `{`, `}`) and a big gradient bracket pair closes round it.
- **Screens.** My screens float in a rounded frame with a thick glowing halo (pink, orange, blue) on black or cream, tilted a few degrees; a black prompt pill types a request inside the same halo. Cursors with name tags show collaboration.
- **End.** The gradient alone with a short closing question, then the logo on black and the web address.
- **Words are never drawn by an image model.** Every word is set in code.

### On-screen type (set in code)

- **Font:** Inter Display for big words, Inter for everything else (free). If I said yes to a site's brand and its font is free, use it.
- **Sizes (1920x1080):** big words 180 to 260 px Bold; counters 220 px Bold Italic; short lines 56 px Medium; prompt text 34 px Regular, white on black; screen labels 18 to 24 px.
- **Typing:** about 22 to 26 characters a second with a caret (big words type slower, about 10 a second); code glyphs scramble for 0.3 seconds before settling.

## Motion and pacing

- **Cuts and morphs on the beat,** a new shot about every 2 seconds in the word runs, longer (4 to 6 seconds) on screens. A gradient shape often morphs into the next shape instead of cutting.
- **Gradients breathe:** they swell from an edge in about 1.5 seconds and keep drifting slowly while a shot holds.
- **How it is timed** (80 seconds; use it as the pacing model):

  | Time | What happens |
  |---|---|
  | 0 to 2 s | A word on a field of glossy pink bubbles, which shrink to one dot |
  | 2 to 6 s | A small sentence on cream; a word scrambles into code glyphs; gradient brackets close round it |
  | 6 to 9 s | A gradient word, then the logo on a full grainy gradient |
  | 9 to 12 s | Single words on black and on gradient shapes (a star), one per beat |
  | 12 to 18 s | A short line, then a counter running up beside a glowing line, then the last words of the claim |
  | 18 to 23 s | A gradient star in a cloud shape, then things made with the product, quick cuts |
  | 23 to 34 s | A black prompt pill types a request inside a glowing halo; the halo shrinks into a screen frame; the screen builds inside it |
  | 34 to 42 s | Cursors with name tags on cream, invite, avatars, a dashboard |
  | 42 to 56 s | A ring target, a prompt box in edit mode, a page being edited with a side panel |
  | 56 to 64 s | Gradient words, a publish button, a site on a laptop in a room |
  | 64 to 72 s | Black pages: "Introducing" a new mode, a code button, a code editor, short white lines |
  | 72 to 80 s | Closing question on the gradient, a heart icon, the logo, the web address |

- **Words** rise 40 px and fade in over about 0.5 seconds; two-word lines can arrive word by word on the beat.
- **Halo frames** grow or shrink round their content in about 0.6 seconds; the glow pulses slowly.
- **Counters** run up over about 1.6 seconds, fast then slow, with the digits smeared while they run fast, while the line draws ahead of them.

## Sound

Target sound: it is music only (no voice), an upbeat track at about 110 beats a minute, mastered loud (about -12 LUFS). About 23 real effects a minute sit on top: short high ticks on word beats, a long whoosh as the logo appears, and quick clicks and swishes while a page is being edited; the rest of the peaks are the music's own accents on a 1.1 second grid. Videos made with this style have a voice-over.

- **Voice:** one take for the whole script (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear library voice and tell me which. Get word-level timings with it. Direct it as warm, bright and a little playful, with clear pauses between word beats.
- **Music:** one upbeat retro-pop electronic track, no vocals, about 110 to 120 beats a minute. Use `sounds/music.ogg` (85 seconds) unless I ask for a new one. About 9 LU under the voice; cut word beats on its beat.
- **Sound effects:** one on most word beats and every morph (the style peaks roughly every half second from about 9 seconds). Use the set in `sounds/` (`click.ogg`, `pop.ogg`, `whoosh.ogg`, `chime.ogg`, `morph.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |---|---|---|
  | Click | Cursor clicks, buttons, a publish press | "A small soft click, dry" |
  | Pop | Words, bubbles and cards springing in | "A bright round pop, short" |
  | Whoosh | A gradient swelling in, a cut to black | "A soft airy whoosh, half a second" |
  | Chime | A counter landing, the closing line | "A short warm two-note chime" |
  | Morph | One shape turning into another, the halo shrinking round a screen | "A long smooth whoosh that rises then falls, one second" |

  Put each effect's loudest point exactly on the frame where its moment happens.
- **Mix:** voice normalised to about -16 LUFS. Click about 22 dB under the voice, pop about 20 dB under, whoosh about 18 dB under, chime about 18 dB under, morph about 16 dB under. Then the full mix to -14 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken script at about 140 words a minute. Shape: a bold claim split into word beats (each beat one or two words on screen), the turn ("but that's about to change"), the product name, one number, then one short section per thing it does (each tied to one screen in the halo), then a closing question and the call to action. Keep every fact in the source. Under each line, note in a few words what the shot shows. Show me the script as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the script into shots of 1 to 2 seconds for word beats and 4 to 6 seconds for screens, and give each one: the voice line, the page (cream, gradient or black), the shape, the words, the screen, any morph into the next shot, and the sounds. Save it as `storyboard.md`.
3. **Cost check.** All code, unless you use Blender for the glossy bubbles (render time only). With my own voice it costs nothing beyond Claude. Tell me the total before spending anything, and offer the free route if it is high.
4. **Screens and pieces.** Build each screen as a clean card in HTML and CSS from my screenshot, set it inside the halo frame, and draw the gradients, shapes and counters from the kit.
5. **Sheet.** Build one frame per shot at the video's size, put them on one numbered sheet with the voice line under each, and three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings. If I recorded it myself or used another tool, get the word timings with Whisper. Snap word beats and morphs to the nearest beat of the music.
7. **Frames.** Render every shot at 30 fps, starting from `kit/sunset.py`. Draw the grainy gradients and words from the kit, render screens from HTML as transparent layers, and add grain last over the whole frame.
8. **Check frames.** Before the full render, render single frames at the busiest moments and compare them with `examples/keyframes/`. Fix any gradient with banding (raise the grain), any word that sits on the brightest part of a gradient and loses contrast, any screen text too small to read.
9. **Sound.** Place the effects from `sounds/` on their moments, add the music, and mix. `sounds/README.md` gives the level for each sound.
10. **Deliver.** One MP4 at the size I chose in stage 1 (1920x1080, 1080x1920 or 1080x1350), 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep visible grain on every gradient.
- Do use one or two words on screen at a time.
- Do morph shapes into each other instead of cutting where you can.
- Do put every screen inside the glowing halo frame.
- Don't use flat, smooth gradients without grain.
- Don't put more than about six words on screen at once outside a screen.
- Don't use cool greys or muted colours as the main look.
- Don't copy another brand's logo, wording, screens or product. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/sunset-grain/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without any other brand's logo, names, screens or wording.
- The grain is still visible in the final MP4 (look at a gradient at 100 percent).
- Every word has enough contrast against the gradient behind it.
- Every on-screen word is spelled right, and typed words finish before the shot moves on.
- No text is cut off at the video's size, and all of it reads on a phone.
- The voice is clear over the music and the effects for the whole video.
- The final file plays from start to end with sound.
