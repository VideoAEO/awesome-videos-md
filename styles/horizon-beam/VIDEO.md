# Horizon Beam video style

A short, cinematic logo reveal in deep night blue. A row of frosted glass app panels hangs in the dark, lit from above by a cold blue beam; the panels curve round like a bracelet, a magenta flare washes through, and they collapse into one bright four-point star. The star becomes the logo's mark, the name fades up beside it, and the beam settles on a glowing planet horizon at the bottom of the frame. It suits a launch teaser or the end card of a longer video.

> **Credit.** This style is inspired by a product reveal by Zelios. All credit for the original video goes to them. This file describes the editing style in our own words. It is not a 1:1 copy of that video, and videos made with it won't be either.



## At a glance

| | |
|---|---|
| **Good for** | Launch teasers, logo reveals and end cards (5 to 15 seconds), "coming soon" social posts, the opening sting of a longer video. AI and tech products. |
| **Not good for** | Anything that has to teach or show steps: product demos, explainers, thought leadership and testimonials. Light or warm brands. |
| **Best audience** | Tech and AI audiences: founders, developers, early adopters following a launch. Cinematic, sci-fi taste. |
| **Pros** | Looks like an expensive brand sting from a few simple parts. Short, so it is fast to make. Works as a reusable intro or outro for every other video. |
| **Cons** | Says almost nothing: one name and one line. Long versions get repetitive. The glass panels look richest with an image tool for their faces. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/horizon-beam
```

Then open and look at every image in `styles/horizon-beam/reference/` and pull a few frames from `styles/horizon-beam/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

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
| Every word, number, card and UI piece | **Code: HTML and CSS in headless Chrome** (Playwright or Puppeteer), or Python with Pillow | Required, free |
| Glass panels, star, beam and horizon | **Code: Python with Pillow and NumPy**, starting from `kit/horizon.py` (glows, beam, curved planet edge), with the panels as CSS 3D cards | Required, free |
| Panel faces | **OpenArt** (or a similar image generator) for the frosted glass texture and soft icons on each panel face, or my own app screens | Plain frosted cards with a code-drawn circle icon. The panels look flatter but still read |
| Sound effects | The set in `sounds/`: sparkle, swell, whoosh, hum. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, and the free font named under "Look" | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo (teaser, logo reveal), social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | A logo (SVG or transparent PNG, ideally with a simple mark) and the product name and one tagline. Three to five app screenshots (1080 px+) if the panels should show the real product | Brand colours (one cool main colour, one warm flash colour) |
| Social short | None in general vibe | A logo; the name and one line |

**General vibe (no screenshots):** Social short needs no screenshots: the panels show soft frosted glass faces with a simple round icon each, unbranded. A promo always needs my real logo, and my screenshots if the panels show the product.

**Does not make:** product demo, explainer, thought leadership and testimonial: the style reveals a name, it can't explain or walk through anything. Suggest a style from `styles/index.md` that does.

## Reference images

This style was drawn from an inspiration video, which is kept here so you can see the look, motion, pace and sound for yourself. `reference/stills/`, `reference/avoid/` and an example made with this prompt come later.

| Folder | What is in it | How to use it |
|--------|---------------|---------------|
| `examples/preview.mp4` | The inspiration video this style was drawn from (6.9 second reveal, 16:9, 736x414, 30 fps, silent) | Watch it first, start to end. It is the source of truth for the look, the motion and the pacing |
| `examples/keyframes/` | Six key frames, one per scene: five glass panels under the beam (0.5 s), the side panels turning in (2.0 s), the magenta flare as the bracelet closes (3.0 s), the collapse into the star (3.5 s), the white star alone (4.0 s), the end card over the horizon (5.5 s) | Check every still and shot you make against them |
| `reference/inspiration/` | 13 frames across the whole video, named by their time in seconds | The target for colours, shapes, light and layout |
| `reference/frames/` | 2 frames with words on screen | The target for type: size, weight, placement and how few words there are |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

Copy the look, not the content. The inspiration video belongs to someone else: never use its logo, wordmark, names, words, figures, footage, music or sounds in my video, and never use its frames as images in my video.

## Look

- **Frame.** Made for 16:9, 1920x1080. Panels centred, the horizon arc along the bottom 15 percent, the logo just above the middle. For 9:16 (1080x1920) stack three panels vertically in the middle, put the horizon in the bottom fifth and the logo in the upper third. For 4:5 (1080x1350) use the 16:9 layout with three panels instead of five. Sizes below are for 1920x1080; scale them to the short side.
- **Night stage.** Near-black blue `#090B18` fading to `#0F1734` at the edges, with a soft vertical beam of light from the top centre in `#3575B3` to `#4B93E1`, brightest at the top, feathered wide.
- **Glass panels.** Five tall rounded panels (about 300x420 px, 24 px corners) in a row, frosted dark blue glass with a bright rim `#79A1E3` where the beam catches them, a soft round icon on each face. The middle panel is brighter and nearer.
- **Magenta flash.** Once, a wide soft flare of `#C03BD8` to `#8A73C3` sweeps across behind the panels as they curve together.
- **The star.** A four-point star with concave sides, pure white with a cool blue glow, about 160 px. It is the hinge: the panels collapse into it and it becomes the logo mark.
- **Horizon.** A huge planet edge: a thin bright arc `#4B93E1` along the bottom, the beam landing on it as a glow, dark below.
- **End card.** The star mark and the name in white, about 64 px, centred; one small grey-blue line under it (about 18 px, `#7F95B8`), one or two words of it picked out in brighter blue.
- **Words are never drawn by the image model.** Every word on screen is set in code. Image prompts must ask for no text.

### On-screen type (set in code)

- **Font:** Inter (free, Google Fonts), Medium for the name, Regular for the line. If I said yes to a site's brand and its font is free, use that.
- **Name:** about 64 px white with a faint blue glow. **Line:** about 18 px `#7F95B8`.
- **Arrival:** the name fades in from left to right behind a soft mask in 12 frames as the star settles; the line follows 0.3 seconds later.

## Motion and pacing

- **Slow, steady camera.** A gentle push in on the panels, never shaking.
- **The bend.** The row of panels curves round (outer panels swing towards camera in 3D) until it closes like a bracelet, over about 1.5 seconds.
- **The collapse.** The magenta flare sweeps, the bracelet shrinks fast into the white star (about 0.4 seconds), the star spins a quarter turn and settles.
- **The reveal.** The star slides left as the name wipes in beside it; the beam brightens and the horizon arc rises into frame.
- **How the inspiration is timed** (6.9 seconds, the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 1.5 s | Five glass panels in a row under the beam; camera pushes in, the side panels turn towards camera |
  | 1.5 to 3 s | The row curves into a bracelet and brightens |
  | 3 to 4 s | Magenta flare; the bracelet collapses into the white four-point star |
  | 4 to 5 s | The star becomes the logo mark; the name and line fade in |
  | 5 to 6.9 s | Hold on the end card with the beam on the horizon arc |

## Sound

I could not listen to the inspiration's audio. What is below comes from its loudness peaks matched to the frames, and the sounds in `sounds/` were picked by their descriptions and levels, not by ear.

- **Voice:** one take for the whole script (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear library voice and tell me which. Get word-level timings with it. Direct it as calm and low, almost a whisper of a tagline. Most videos in this style need no voice, only the name and line on screen: ask me in stage 1.
- **Music:** one uplifting sci-fi ambient piece, no vocals. The inspiration is silent, so the music and sounds were picked for its look. Use `sounds/music.ogg` unless I ask for a new one. About 12 LU under the voice.
- **Sound effects:** a few small sounds, each on the exact frame of the thing it marks. Use the set in `sounds/` (`swell.ogg`, `whoosh.ogg`, `sparkle.ogg`, `hum.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Swell | The panels curving together (start it 1 second early so it peaks on the collapse) | "A soft rising sci-fi swell, one second, airy" |
  | Whoosh | The magenta flare sweeping across | "A very short airy swish" |
  | Sparkle | The star appearing and settling | "A small bright glass chime" |
  | Hum | A low bed under the opening panels and the beam, faded in and out | "A quiet low electronic hum, steady" |

- **Mix:** voice normalised to about -16 LUFS. Swell about 18 dB under, whoosh about 18 dB under, sparkle about 20 dB under, hum about 26 dB under (under the voice). Then the full mix to -14 LUFS with a true peak of -1.5 dB. With no voice, set the music to about -16 LUFS and keep the effects at the same distance under it.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the end card first: the name and one line of up to six words. If I want a voice, write one or two short lines (under 20 words) said over the panels. Keep every fact in the source. Show me the script as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Plan the four moves (panels, bend, collapse, reveal) with their lengths, what each panel face shows, and where each sound lands. Save it as `storyboard.md`.
3. **Cost check.** Say which tools you will use and which free fallbacks. Look up the current credit cost of any paid tool, tell me the total, and offer the free route if it is high.
4. **Panel faces.** If an image tool is connected, generate one frosted glass panel face per panel on plain black. Give two frames from `reference/inspiration/` to the image tool as a style reference:

   > A tall rounded frosted dark blue glass panel, soft round glowing icon in the middle, bright cool rim light from above, on a plain black background. No text, no letters, no logos.

   If the panels show my product, put my screenshots on the faces in code instead, darkened and blue-tinted.
5. **Sheet.** Build one frame per shot at the video's size with the words on, put them on one sheet, numbered, with the voice line and the transition under each, and three frames from `reference/inspiration/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings (skip if I chose no voice). If I recorded it myself or used another tool, get the word timings with Whisper. Work out when each shot starts and nudge the changes onto the nearest beat of the music.
7. **Frames.** Build every frame at 30 fps starting from `kit/horizon.py` (stage, beam, horizon, star). Render the panels as CSS 3D cards (or Python perspective warps) so the curve is exact, and composite the flare as a soft additive glow.
8. **Check frames.** Before the full render, render single frames at the busiest moments and compare them with `examples/keyframes/` and `reference/`. Fix any panel that warps unevenly, a star with straight (not concave) sides, banding in the beam, a name that is soft after it settles.
9. **Sound.** Place the effects from `sounds/` on their frames, add the music, and mix. `sounds/README.md` gives the level for each sound.
10. **Deliver.** One MP4 at the size I chose in stage 1 (1920x1080, 1080x1920 or 1080x1350), 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep the stage dark blue and nearly empty.
- Do use one warm flash only, once.
- Do make the star the hinge between panels and logo.
- Do hold the end card for at least 1.5 seconds.
- Don't add more words than a name and one line.
- Don't shake the camera or flicker the beam.
- Don't use a light background.
- Don't copy the inspiration's name or mark. Copy the look.

## Checks

Before you call the video done:

- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without the inspiration's logo, names, words or figures.
- The beam and horizon have no visible banding (add 1 percent grain if they do).
- The collapse into the star reads in one move.
- The end card holds steady and sharp.
- Every on-screen word is spelled right, and no text is cut off at the video's size.
- The voice (if any) is clear over the music and effects for the whole video.
- The final file plays from start to end with sound.
