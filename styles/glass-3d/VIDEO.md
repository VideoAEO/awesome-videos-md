# Glass 3D video style

A dark, cinematic explainer. Every shot has one glowing 3D glass object in the centre of a near-black stage, with one short headline on top. It suits a story or an argument told in simple visual metaphors: a pile, a door, a figure on a pedestal.

## At a glance

| | |
|---|---|
| **Good for** | Explainers and thought-leadership videos that tell a story through simple metaphors (a pile, a door, a figure on a pedestal). YouTube videos of 1 to 5 minutes. |
| **Not good for** | Promos, product demos and testimonials: it never shows real screens, products or faces. Fast-cut shorts. |
| **Best audience** | B2B and professional audiences who watch to learn: founders, marketers, job seekers, career and business topics. Viewers who like calm, premium, cinematic videos. |
| **Pros** | Looks premium and cinematic. Recurring objects make the video feel like one world. Works for abstract ideas that are hard to film. |
| **Cons** | The most expensive style: every shot needs a generated still, and moving clips cost far more. Needs an image tool. Can feel slow for short attention spans. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/glass-3d
```

Then open and look at every image in `styles/glass-3d/reference/` and pull a few frames from `styles/glass-3d/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/glass-3d/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. This style needs an image tool: if OpenArt or a similar image generator is not connected, stop here, tell me how to connect one, and do not go on until it works. For any other missing paid tool, do not stop: tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make one still per shot and put them on a single sheet with the voice line and on-screen words under each.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|------------------------------|
| The agent | **Claude** (Claude Code, on the strongest model you have) | Required |
| Images | **OpenArt**, with the reference stills attached | **Required.** OpenArt or a similar image generator must be connected to Claude before starting. There is no fallback: this style is its 3D glass images |
| Moving clips | **OpenArt** image-to-video | If your image tool can't animate, Claude moves each still in code: a slow push or drift, with particles |
| Sound effects | The set in `sounds/`: click, tap, shimmer, hit. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included. With **ElevenLabs** connected you can ask for a new track |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Python with Pillow and NumPy, the Inter font | Free |

Claude and an image tool are required. The other paid tools make it look and sound better; a missing one of those is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** explainer, thought leadership, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | None. Every picture is generated | Logo for the wordmark (PNG or SVG, transparent background) |
| Thought leadership | None | Logo; the link to the post or talk the video is drawn from |
| Social short | None | Logo |

**General vibe (no screenshots):** every type here already needs no screenshots. This style never shows product screens.

**Does not make:** promo, product demo or testimonial. This style never shows real product screens, product photos or faces, so it cannot show the product or the customer. Suggest a style from `styles/index.md` that does.

## Reference images

Everything in `reference/` comes from a real video made in this style. Look at all of it before you plan a shot, and again whenever you judge your own work.

| Folder | What is in it | How to use it |
|--------|---------------|---------------|
| `reference/stills/` | Seven raw stills, before any words were added | The target for every image you generate: the materials, the light, the empty stage, the framing. Give two or three of them to the image tool as a style reference |
| `reference/frames/` | Six frames from the finished video, with words on | The target for type and layout: headline size and position, chips, the counting number, the source chip |
| `reference/avoid/` | Three stills that were made for the same video and are off-style | What to reject: scenery, rocks, heavy machinery, realistic buildings |
| `examples/preview.mp4` | The finished example video, 82 seconds, with the sounds from `sounds/` | Pull a frame every second or so across two transitions to see the motion, and listen to the sound level |
| `examples/keyframes/` | Six key frames from the example video, one per scene, with words on | A quick look at the finished look across the video: the stage, the glow, the headline. Check every still and shot against them |
| `examples/storyboard.jpg` | The storyboard sheet | The layout of the sheet you show me in stage 4 |

The video in `examples/preview.mp4` is the source of truth. The key frames in `examples/keyframes/` are supporting context: look at them whenever you make or judge a still or a shot, so the result matches the video's look as closely as possible. Where a key frame and the video differ, go by the video.

Copy the look, not the content. Do not reuse these objects, words or numbers unless my script calls for them, and never use the reference images themselves in my video.

## Look

- **Frame.** The size I chose in stage 1. The style is made for 16:9, 1920x1080. For 9:16 (1080x1920), put the headline in the top third and the object centred below it. For 4:5 (1080x1350), keep the 16:9 layout with less empty space at the sides. Type sizes below are for a short side of 1080 px.
- **Stage.** Near-black, tinted slightly toward the accent colour. A dark, wet, reflective floor. Nothing else in the room: no landscape, no rocks, no buildings, no city.
- **One hero object per shot, centred.** It is a real-looking 3D render, not a flat icon. Materials are frosted or clear glass with slight thickness and bright edges, lit from inside or below in the accent colour.
- **One accent colour.** It is the only colour in the video. If I said yes to using a site's brand, this is that site's main brand colour (if it is too dark to glow on black, use a brighter shade of it and tell me), the wordmark is that site's name or logo, and its headline font replaces Inter Display if it is free to download. Use it for glow, light cables and key words. Everything else is black, grey glass and silver.
- **Atmosphere.** Soft bloom, a few drifting particles, shallow depth of field, a light vignette and very faint film grain.
- **Recurring objects.** Choose four to six objects that stand for the ideas in the script and bring them back, so the video reads as one world. Examples: a tall stack of glass cards for "the pile", a simple faceless glass figure on a glowing pedestal for the person in the story, a neon light cable for a connection, a glowing glass doorway for the goal, a glass orb with a glowing network inside for "the AI".
- **Never shown.** No real faces, no real logos, no real product screens. People are simple glass figures.
- **Words are never drawn by the image model.** Every word on screen is set in code on top of the footage. Image prompts must ask for no text.

### On-screen type (set in code)

- **Headline:** a display sans (Inter Display SemiBold or similar), 70 to 110 px at 1080p. Silver, running from white at the top to a soft grey-green at the bottom. The one or two key words are in the accent colour with a soft glow.
- **One headline per shot at most**, and it is a short version of the spoken line. Seven words or fewer. No paragraphs.
- **Chips:** small frosted-glass pills for labels. They blur whatever is behind them and have a bright thin edge. Text is a UI sans (Inter Medium), 24 to 40 px, with an optional accent dot.
- **Numbers:** a statistic counts up from zero in the accent colour. Put the source name in a small dim chip near the bottom. Do not say the source name aloud.
- **Backing:** put a soft, blurred dark patch behind any text that crosses a bright object, so it always reads.
- **Wordmark:** the brand name or logo, small, top left, throughout.

## Motion and pacing

- **A new picture about every 6 to 11 seconds.**
- **Something is always moving, and nothing is frantic.** Eased curves only. No linear motion.
- **Camera:** every shot has a slow drift, push or orbit, so the object shows real depth.
- **Text:** each word glides up about 30 px out of a blur as it is spoken, staggered by about 0.07 seconds per word. It leaves by fading up into a blur.
- **Chips:** pop in with a damped spring overshoot (start at about 82 percent size), then float gently by a few pixels.
- **Transitions push forward:** the outgoing shot zooms in by about 16 percent and blurs while the next shot comes into focus from a blur. About 0.55 seconds in total. No hard cuts, no wipes, no whooshes.
- **Callbacks:** bring an earlier shot back later, changed, to show progress. For example, a closed door that is open by the end.
- **Open and close:** fade in from black over 0.6 seconds and out over 0.9 seconds.

## Sound

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has (`eleven_v4` when this was written), default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear, relaxed, conversational library voice and tell me which. Direct it as a relaxed person talking to one friend, not a documentary narrator. Get word-level timings with it.
- **Music:** one quiet electronic bed with no vocals. Use `sounds/music.ogg` unless I ask for a new one. Keep it about 17 LU under the voice, ducked further whenever the voice speaks, with a fade in and out.
- **Sound effects:** few and quiet. Use the set in `sounds/` (`click.ogg`, `tap.ogg`, `shimmer.ogg`, `hit.ogg`), the same ones as the example video. Only if I ask for custom sounds and ElevenLabs is connected, generate them from these prompts and reuse the same files all the way through:

  | Sound | Use it for | Prompt |
  |-------|-----------|--------|
  | Click | A button press | "A single soft, muted interface click, short and dry, no reverb" |
  | Glass shimmer | Things dissolving or fading | "A gentle airy glass shimmer, soft and unpitched, about one second, fading out" |
  | Low hit | The two or three most important lines | "A soft deep cinematic thud, low and round, no metallic ring, short tail" |
  | Glass tap | A label landing | "A light tap on thick glass, short, soft and unpitched" |

  For an 80 second video, about seven effects in total. No whooshes, no risers, no dings. Listen for anything bright or pitched and regenerate it.
- **Mix:** voice normalised to about -15 LUFS, then the full mix to -15 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken script for the target length, at about 150 words a minute. Open on a moment the viewer recognises. Keep every fact in the source. Show me the script as plain text and wait for my yes before step 2. If I ask for changes, make them and show it again.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Choose the recurring objects first. Then split the script into shots, and for each one write: the voice line, the hero object, the on-screen words and the motion. Save it as `storyboard.md`.
3. **Cost check.** Say which tools you will use and which free fallbacks. With paid tools, each shot needs one image and one image-to-video clip: look up the current credit cost of both, tell me the total for stills and for the full video, and offer the free route (stills moved in code, no generated sound) if it is high.
4. **Stills.** Generate one image per shot, in the video's shape. Upload two or three images from `reference/stills/` and attach them to every generation as a style reference (in OpenArt, as reference images; in another tool, whatever it calls style or image reference), so the tool copies the glass, light and stage, not the objects. Use this prompt, changing only the object line:

   > Cinematic 3D render, [16:9, 9:16 or 4:5]. [THE HERO OBJECT AND WHAT IT IS DOING], centred, made of frosted and clear glass with slight thickness and bright edges, lit from within by [ACCENT COLOUR] light. Near-black studio with a dark wet reflective floor, completely empty background, no landscape, no buildings. Soft bloom, a few drifting particles, shallow depth of field, subtle film grain. Minimal composition with empty space at the top for a headline. No text, no letters, no numbers, no logos, no people, no faces.

   Look at every still side by side with `reference/stills/`. It should look like a frame from the same video: same glass, same light, same empty stage. Regenerate any that does not, and any that has text, a busy background, a realistic building, a second colour, or that looks like the images in `reference/avoid/`.
5. **Sheet.** Put the stills on one sheet, numbered, with the on-screen words and the voice line under each. `examples/storyboard.jpg` shows the layout. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings. If I recorded it myself or used another tool, get the word timings by transcribing it with Whisper. Work out from the timings when each shot starts and ends.
7. **Clips.** If no image-to-video tool is connected, skip to step 8 and move each still in code instead: a slow eased push or sideways drift of 4 to 8 percent over the shot, with a few drifting particles drawn on top, so no shot is a frozen frame. Otherwise animate each still with an image-to-video model, using the still as the first frame. Pick a clip length close to the time the voice spends on that shot. Use this prompt, changing only the first sentence:

   > [ONE SENTENCE ON WHAT MOVES, for example "The cards keep flowing through the orb while the camera orbits slowly to the left."] Slow, eased camera moves only. Keep every object and colour exactly as in the image. No new objects, no text, no morphing, no cuts.

8. **Fit clips to the voice.** Where a clip is shorter than its shot, slow it down by up to about 1.5 times with motion interpolation (ffmpeg `minterpolate`), then upscale to the video's size.
9. **Overlays.** Write a script that builds every frame at 30 fps: the clip, the push transition, the headlines, chips and counters timed to the word timings, then the vignette and grain. `kit/comp.py` is a working example; adapt it, do not copy its words or timings.
10. **Check stills.** Before the full render, render single frames at the busiest moments and look at them next to `reference/frames/`. Fix any text that is cut off, overlaps the object, is hard to read, or is a different size, weight or position from the reference.
11. **Sound.** Use the effects and music in `sounds/` (or custom ones if I asked and ElevenLabs is connected). Then mix. `kit/mix.py` is a working example, and `sounds/README.md` gives the level for each sound.
12. **Deliver.** One MP4 at the size I chose in stage 1, 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep one object, one idea and one headline per shot.
- Do reuse the same few objects across the video.
- Do set every word in code.
- Do compare your stills and frames with `reference/` before you show me anything.
- Don't copy the reference content. Copy the look.
- Don't let the image model write text or draw a face.
- Don't add a second accent colour.
- Don't use realistic scenery. If a still has rocks, a skyline or furniture, redo it.
- Don't put a headline over the brightest part of the object without a dark backing.
- Don't use hard cuts, whooshes or fast camera moves.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/glass-3d/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video, put next to three from `reference/frames/`, look like the same series.
- Every on-screen word is spelled right and matches what the voice says at that moment.
- No shot holds a still frame; something moves in every shot.
- No text is cut off at the video's size, and all of it reads on a phone.
- The voice is clear over the music for the whole video.
- No real logo, face or product screen appears.
- The final file plays from start to end with sound.
