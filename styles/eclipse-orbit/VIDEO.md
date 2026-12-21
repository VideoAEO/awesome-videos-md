# Eclipse Orbit video style

An abstract, cosmic idea film on pure black. Soft hot-pink light does all the work: a glowing sphere drifts past a huge crescent, an eclipse ring frames a few small words, a field of pink spheres fills the frame, a comet streaks through a haze of colour, and coloured planets lock into orbit around a glowing ring that holds the one key word. Words are tiny, lower case and centred. It suits a short argument or a "why now" opener for an idea, a category or a launch.

## At a glance

| | |
|---|---|
| **Good for** | Thought-leadership openers and "why now" films (15 to 45 seconds), category or vision statements, abstract promo teasers for AI and deep-tech products, social shorts with one idea. |
| **Not good for** | Product demos and testimonials (no screens, no faces), and anything that needs to show how a product works. Long explainers. |
| **Best audience** | Founders, investors and tech audiences who like cinematic, idea-led brand films. AI, research, climate and space companies. |
| **Pros** | Feels cosmic and big without any real footage or 3D. Every shot is light and shape, so it is fully drawn in code. Turns a plain sentence into a mood. |
| **Cons** | Abstract: it can't show the product. Tiny words mean the voice must carry the message. Glows band easily if rendered badly. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/eclipse-orbit
```

Then open and look at every image in `styles/eclipse-orbit/examples/keyframes/` and pull a few frames from `styles/eclipse-orbit/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/eclipse-orbit/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code, on the strongest model you have) | Required |
| Spheres, rings, comet, orbits and glow | **Code: Python with Pillow and NumPy**, starting from `kit/eclipse.py` (soft additive glow spheres, eclipse ring, orbit lines, comet trail) | Required, free |
| Words | **Code**: HTML and CSS in headless Chrome, or Pillow | Required, free |
| Sound effects | The set in `sounds/`: whoosh, swell, ping, pop. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, and the free font named under "Look" | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** thought leadership, explainer (short, conceptual), promo (teaser), social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Thought leadership | None; the source link if there is one | A logo for the end |
| Explainer | None | A logo |
| Promo | A logo (SVG or transparent PNG) and the product name | Brand colours (one hot glow colour plus up to three planet colours) |
| Social short | None | A logo |

**General vibe (no screenshots):** Every type here already needs no screenshots: the style never shows screens.

**Does not make:** product demo (it can't show a product working) and testimonial (no faces or quotes). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, rebuilt in code with our own words and a made-up product ("lumen"), with the music and sounds in `sounds/`.

| File | What it is | How to use it |
|------|------------|---------------|
| `examples/preview.mp4` | Our own example (20.5 s, 16:9, 1280x720, with music and sound) | Watch it first, start to end. It is the source of truth for the look, the motion and the pacing |
| `examples/keyframes/` | Six frames from it, one per scene | Check every still and shot against them |

Where a key frame and the video differ, go by the video. Copy the look, not the content: the example's words and names are made up. Never show another company's product, logo or screens unless they are mine to show.

## Look

- **Frame.** Made for 16:9, 1920x1080. Words always sit dead centre. For 9:16 (1080x1920), centre every shape and scale the rings and spheres to about 80 percent of the width; the sphere stream narrows to the middle third. For 4:5 (1080x1350), keep the 16:9 shapes at about 85 percent scale. Sizes below are for 1920x1080; scale them to the short side.
- **Black.** Pure black `#000000` to `#050306`. No stars, no texture. Everything that is not black is light.
- **Hot pink light.** The glow colour runs from pale pink `#EDABAA` at the hot core through `#C55B79` to deep crimson `#64052C` at the edge, always soft and blurred, added on top of the black (screen blend).
- **Shapes.** A glowing sphere with a hot white-pink core; a planet rising from the bottom like a horizon (a thin lit edge with pink haze above it); an eclipse ring (a black disc with a glowing pink rim, about 500 px across); a stream of soft spheres of many sizes drifting upward, the near ones big and bright, the far ones small and dim, with a clear lane in the middle for the words; a comet (a bright sphere with a hazy trail of violet `#6A3BD8`, yellow `#E8C547` and magenta); a thick glowing ring with thin white orbit lines around it.
- **Planets.** Small glossy spheres about 50 px across in pink `#F06A8E`, sky blue `#3FB3F0`, violet `#9A7BF0` and coral `#F2907A`, each with a light top and a darker bottom, on thin white orbit lines (1 px, 60 percent opacity).
- **Words.** Tiny, lower case, centred, white: one short phrase at a time. They always sit on black or inside the eclipse ring, never over a bright glow.
- **End.** The glowing ring with the key word inside and the planets on their orbits; my logo small under it if I have one.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Outfit (free, Google Fonts), Regular, lower case. If I said yes to a site's brand and its font is free, use that.
- **Size:** about 48 px for a phrase (a three-word phrase spans about a quarter of the width), 50 px for the key word in the ring. White, 90 percent opacity.
- **Arrival:** each word rises into place in about 0.22 s, from about 72 percent size and half a line lower, out of a light blur; words follow each other 0.1 to 0.3 s apart. The first phrase can sweep in right to left with a short sideways smear. Words leave by smearing sideways and fading, left to right, in about 0.3 s.

## Motion and pacing

- **Everything drifts.** Spheres and rings move slowly and steadily; the camera never cuts hard.
- **Scene changes are light moves.** A sphere rises out of frame, a ring shrinks away to a point, the comet streaks and leaves a new scene behind it.
- **The comet.** A bright sphere crosses the frame with a long hazy trail and tiny coloured sparks, growing as it nears the camera, then shrinking back to a dot.
- **Orbits keep turning.** At the end the planets fly in on curved paths and keep circling, the inner ones faster, while the camera pulls back in one smooth move. Never stop and start: every move in the end scene is one continuous glide.
- **How the example is timed** (20 seconds, the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 3.1 s | A stream of soft pink spheres swells in and drifts upward, near ones faster; a phrase rises word by word in the clear middle, smears out, and the spheres shrink back to dots |
  | 3.1 to 6 s | A pink sphere rises fast past a thin planet edge (0.5 s), then the planet rises from the bottom: its lit edge with pink haze above, a short phrase on the dark side just under the edge. The one hard cut is at 6 s |
  | 6 to 8 s | The eclipse ring: a black disc with a pink rim settles to centre over about 1 s while three words rise inside it one by one; in the last 0.5 s the ring shrinks to a point and fades while the words smear out |
  | 8 to 15.4 s | A comet shoots in from one side, creeps across with smoke and outline sparks, comes close (about 10.4 s) with magenta haze and pulsing light lines, then at about 13.5 s shrinks away leaving a wavy pink trail; a phrase rises in its haze |
  | 15.4 to 20.5 s | A thick out-of-focus ring glides in from the side while the trail fades; four planets fly in round their orbits and keep circling; the key word fades up inside the ring; the camera pulls back in one smooth move to the end |

## Sound

The sounds in `sounds/` were picked by their descriptions and levels, and are the ones used in `examples/preview.mp4`.

- **Voice:** one take for the whole script (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear library voice and tell me which. Get word-level timings with it. Direct it as calm, thoughtful and a little hushed, like a film trailer for an idea. In the example there is no voice; small swishes sit on the words rising in the eclipse and on the scene changes, and one high sparkle on the first phrase (about nine clear effects in 20 s, plus accents in the music). Keep that rhythm.
- **Music:** one calm, spacious electronic bed, no vocals. Use `sounds/music.ogg` unless I ask for a new one. About 10 LU under the voice; the scene changes land on its phrases.
- **Sound effects:** a few small sounds, each on the exact frame of the thing it marks. Use the set in `sounds/` (`swell.ogg`, `whoosh.ogg`, `ping.ogg`, `pop.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Swell | A sphere or ring growing, the comet approaching | "A soft rising sci-fi swell, airy, one second" |
  | Whoosh | The comet streaking past, a scene sliding away | "A very short airy swish" |
  | Ping | A phrase finishing, the key word appearing in the ring | "A small soft glass ping" |
  | Pop | Each planet landing on its orbit | "A tiny round drop pop" |

- **Mix:** voice normalised to about -16 LUFS. Swell about 18 dB under, whoosh about 18 dB under, ping about 22 dB under, pop about 24 dB under (under the voice). Then the full mix to -14 LUFS with a true peak of -1.5 dB. With no voice, set the music to about -16 LUFS and keep the effects at the same distance under it.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the script at about 120 to 130 words a minute, 15 to 45 seconds, as one short argument: the problem in two or three lines, the turn ("a new way is needed"), and the key word or name. Keep every fact in the source. Each line must fit in five words or fewer on screen; note the on-screen phrase under each spoken line. Show me the script as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the script into scenes of 2 to 5 seconds, one shape per scene (sphere, crescent, eclipse ring, sphere field, comet, orbit ring). For each: the voice line, the on-screen phrase, the shape, how it turns into the next scene and which sound lands. Save it as `storyboard.md`.
3. **Cost check.** Say which tools you will use and which free fallbacks. Look up the current credit cost of any paid tool, tell me the total, and offer the free route if it is high.
4. **Sheet.** Build one frame per shot at the video's size with the words on, put them on one sheet, numbered, with the voice line and the transition under each, and three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Voice.** Generate the voice-over in one take with word timings (skip if I chose no voice). If I recorded it myself or used another tool, get the word timings with Whisper. Work out when each shot starts and nudge the changes onto the nearest beat of the music.
6. **Frames.** Build every frame at 30 fps in Python starting from `kit/eclipse.py`. Draw each glow as a stack of soft radial gradients added together, render at full size in floating point, and add 1 to 2 percent fine grain before writing each frame so gradients don't band.
7. **Check frames.** Before the full render, render single frames at the busiest moments and compare them with `examples/keyframes/`. Fix any banding in a glow, words over a bright area, any colour outside the pink family and the four planet colours, any hard cut.
8. **Sound.** Place the effects from `sounds/` on their frames, add the music, and mix. `sounds/README.md` gives the level for each sound.
9. **Deliver.** One MP4 at the size I chose in stage 1 (1920x1080, 1080x1920 or 1080x1350), 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep the black truly black.
- Do let pink light carry every scene.
- Do keep words tiny, lower case and centred.
- Do end on the orbit ring with the key word.
- Don't add stars, nebula photos or 3D renders.
- Don't put words over a bright glow.
- Don't cut hard between scenes.
- Don't copy the example's phrases or key word. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/eclipse-orbit/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, with my own words and names.
- No glow bands (step through the brightest frames at full size).
- Every phrase is readable on a phone for at least 1 second.
- The planets keep their colours and orbits steady.
- Every on-screen word is spelled right, and no text is cut off at the video's size.
- The voice (if any) is clear over the music and effects for the whole video.
- The final file plays from start to end with sound.
