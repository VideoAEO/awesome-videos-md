# Spectrum Edge video style

A short, sleek teaser on a near-black stage. A band of spectrum light (blue, green, yellow, red) runs round the edge of one rounded search or prompt field and spills a soft glow, a feature name glows as neon outline type, the camera swoops past a tilted, out-of-focus close-up of a button, a dark answer page streams in at an angle, and light streaks sweep across before a glowing pill carries the last line. It suits a 10 to 20 second teaser for an AI or search feature.

## At a glance

| | |
|---|---|
| **Good for** | Teasers and short promos (10 to 20 seconds) for AI, search or assistant features; social shorts; the opening of a longer launch. |
| **Not good for** | Long videos, product demos with many steps, thought leadership, testimonials, light-mode products. |
| **Best audience** | Tech audiences and product users on social feeds: developers, marketers, early adopters. |
| **Pros** | Instantly reads as "new AI feature". The light band is drawn in code, so it is cheap and exact. Very short, so it is quick to make. |
| **Cons** | Too short for detail: one idea only. The glow must be tuned so it does not band or bloom into mush after compression. Easy to look generic without a clear brand colour order. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/spectrum-edge
```

Then open and look at every image in `styles/spectrum-edge/reference/` and pull a few frames from `styles/spectrum-edge/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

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
| Stage, light band, neon type, streaks, every word | **Code: Python with Pillow and NumPy** from `kit/spectrum.py` | Required, free |
| Answer page and tilted close-ups | **Code: HTML and CSS in headless Chrome** (Playwright), with CSS 3D tilt and blur | Required, free |
| Sound effects | The set in `sounds/`: shimmer, whoosh, rise, click. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or any text-to-speech. Claude gets word timings with Whisper |
| Assembly | ffmpeg, the Inter font | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo (teaser), social short.

| Type | Required assets (how many, what size) | Optional assets |
|---|---|---|
| Promo (teaser) | A logo (SVG or transparent PNG); the feature name; one example question and a screenshot of its answer (1600 px wide+), dark mode if the product has one | Brand colours for the light band (up to four, in order) |
| Social short | None in the general vibe: the question and a short answer as text | Logo |

**General vibe (no screenshots):** a social short can use a generic, unbranded dark answer page drawn in code. A promo always needs my real answer screen, redrawn dark.

**Does not make:** product demo, explainer and thought leadership (it is built for one idea in 15 seconds) or testimonial (no faces). Suggest a style from `styles/index.md` that does.

## Reference images

This style was drawn from an inspiration video, which is kept here so you can see the look, motion, pace and sound for yourself.

| Folder | What is in it | How to use it |
|---|---|---|
| `examples/preview.mp4` | The inspiration video this style was drawn from (15 seconds, 16:9, 720p, with its own music and sound) | Watch it first, start to end. It is the source of truth for the look, the motion, the pace and the sound |
| `examples/keyframes/` | Six key frames, one per scene: `01` a white word on black (0.5 s), `02` the feature name as neon outline type (1.5 s), `03` a tilted close-up of a glowing button (3 s), `04` the field with spectrum light round its edge (5 s), `05` the tilted dark answer page (8 s), `06` light streaks sweeping across (11 s) | Check every frame you make against them |
| `reference/inspiration/` | A frame every four seconds across the whole video, named by its time | The target for colours, type, spacing and how full a frame is |
| `kit/` | Working drawing code for the signature move (see `kit/README.md`) | Start your frames from it |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a frame. Where a key frame and the video differ, go by the video.

Copy the look, not the content. The inspiration video belongs to another company: never use its logo, wordmark, product name, wording, screens, footage, music or sounds in my video, and never use its frames as images in my video.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 (1080x1920) the field is 90 percent of the width in the middle and streaks run diagonally top to bottom; for 4:5 (1080x1350) use the 16:9 layout cropped to the middle. Sizes below are for 1920x1080.
- **Stage.** Near-black `#0A0A0A`, with the faintest warm or cool tint in glow areas. Nothing else.
- **The field.** One rounded search or prompt field (40 px corners, about 900 x 150 px), pure black inside, a thin bright edge. A band of spectrum light (blue `#3B82F6`, green `#22C55E`, yellow `#FACC15`, red `#EF4444`) runs round the edge, brightest at its head, with a soft halo of the same colours spilling 30 to 60 px outward.
- **Neon type.** The feature name in outline letters (Inter Display, 180 px, 3 px stroke) glowing in a blue-to-violet gradient `#3B82F6` to `#7C6CF0`.
- **Close-ups.** A button or pill shot very close, tilted about 20 degrees, mostly out of focus, with a blue rim light.
- **Answer page.** A dark page `#101116` with light text `#EDEDF0`, tilted about 8 degrees in 3D, a thin glowing line along its top edge; the question in 30 px, a "searching..." line in grey, the answer streaming in, one phrase lit in a green-to-yellow gradient.
- **Streaks.** Long thin light streaks in the spectrum colours sweep diagonally across the black.
- **End.** A glowing pill carries the last line in white; a small orb shrinks to the logo.
- **Words are never drawn by an image model.** Every word is set in code.

### On-screen type (set in code)

- **Font:** Inter and Inter Display (free). If I said yes to a site's brand and its font is free, use it.
- **Sizes (1920x1080):** opening word 160 px Medium white; neon name 180 px outline; field text 30 px; answer text 30 px; last line 40 px Medium.
- **Typing:** about 26 characters a second with a caret.

## Motion and pacing

- **Fast and fluid,** a new beat every 1 to 2 seconds, joined by swoops and dissolves rather than hard cuts. The camera is always moving.
- **The light band** travels round the field once every 1.8 seconds, and its colours drift slowly along it.
- **How the inspiration is timed** (15 seconds; use it as the pacing model):

  | Time | What happens |
  |---|---|
  | 0 to 1 s | One white word on black |
  | 1 to 2 s | The feature name as glowing neon outline type |
  | 2 to 3 s | A swoop past a tilted, out-of-focus close-up of the feature button |
  | 3 to 4 s | The field arrives with the light running along its edge; the logo above it, blurred |
  | 4 to 6 s | The field centred, the spectrum band runs round it, a long question types |
  | 6 to 10 s | The dark answer page tilts in: the question, "searching...", the answer streaming |
  | 10 to 12 s | Light streaks sweep across the black |
  | 12 to 13 s | A glowing pill with the last line |
  | 13 to 15 s | A small orb shrinks into the logo |

- **Swoops:** the camera moves past tilted planes with a motion blur of 6 to 10 px on the fast part, easing in and out.
- **The answer** streams in a few words at a time, about 12 words a second.

## Sound

I could not listen to the inspiration's audio (no transcription in the cloud). What is below comes from its loudness peaks matched to the frames; whether it had a voice-over could not be confirmed. Videos made with this style have a voice-over.

- **Voice:** one take for the whole script (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear library voice and tell me which. Get word-level timings with it. Direct it as bright and inviting, quick, one short line per beat.
- **Music:** one bubbly, airy electronic track with a gentle pulse, no vocals. Use `sounds/music.ogg` (60 seconds; use the first 15 to 20) unless I ask for a new one. About 9 LU under the voice.
- **Sound effects:** on the light and camera moments (the inspiration has a soft peak every half second). Use the set in `sounds/` (`shimmer.ogg`, `whoosh.ogg`, `rise.ogg`, `click.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |---|---|---|
  | Shimmer | The light band starting round the field, the neon name lighting up | "A short bright glassy shimmer" |
  | Whoosh | Swoops past close-ups, streaks sweeping | "A fast smooth whoosh, under half a second" |
  | Rise | The answer page arriving, the final pill | "A short soft rising synth swell" |
  | Click | The send button, the logo landing | "A tiny soft click" |

  Put each effect's loudest point exactly on the frame where its moment happens.
- **Mix:** voice normalised to about -16 LUFS. Shimmer about 20 dB under the voice, whoosh about 16 dB under, rise about 18 dB under, click about 22 dB under. Then the full mix to -14 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken script at about 140 words a minute and no more than 40 words: "Meet" plus the feature name, one example question, what happens, and one closing line (the call to action). Keep every fact in the source. Under each line, note in a few words what the shot shows. Show me the script as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the script into 7 to 9 beats of 1 to 2 seconds and give each one: the voice line, what is on screen, how it joins the next beat (swoop, dissolve, streak), and the sounds. Save it as `storyboard.md`.
3. **Cost check.** All code. With my own voice it costs nothing beyond Claude. Tell me the total before spending anything, and offer the free route if it is high.
4. **Screens and pieces.** Build the answer page and close-ups in HTML and CSS from my screenshot (dark, tilted), and the field, band, neon type and streaks from the kit.
5. **Sheet.** Build one frame per shot at the video's size, put them on one numbered sheet with the voice line under each, and three frames from `reference/inspiration/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings. If I recorded it myself or used another tool, get the word timings with Whisper. Put the band's start and each swoop on a beat.
7. **Frames.** Render every shot at 30 fps, starting from `kit/spectrum.py`. Draw the field, light band, neon type and streaks from the kit; render the answer page from HTML as a transparent layer with its 3D tilt.
8. **Check frames.** Before the full render, render single frames at the busiest moments and compare them with `examples/keyframes/` and `reference/inspiration/`. Fix any banding in the glow (add a touch of noise), any glow that swamps the text, any hard cut.
9. **Sound.** Place the effects from `sounds/` on their moments, add the music, and mix. `sounds/README.md` gives the level for each sound.
10. **Deliver.** One MP4 at the size I chose in stage 1 (1920x1080, 1080x1920 or 1080x1350), 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep the stage black and the light only on edges, type and streaks.
- Do keep the spectrum colours in the same order every time.
- Do keep it short: one idea.
- Don't use a light background.
- Don't let the glow cover the words.
- Don't add more than one field or answer page.
- Don't copy the inspiration's logo, wording, screens or product. Copy the look.

## Checks

Before you call the video done:

- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without the inspiration's logo, names, screens or wording.
- The glow has no visible banding in the final MP4.
- The video is 20 seconds or less unless I asked for longer.
- Every on-screen word is spelled right, and typed words finish before the shot moves on.
- No text is cut off at the video's size, and all of it reads on a phone.
- The voice is clear over the music and the effects for the whole video.
- The final file plays from start to end with sound.
