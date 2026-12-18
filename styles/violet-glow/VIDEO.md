# Violet Glow video style

A fast, vertical short in the dark. Bold white words glow on a near-black violet stage, one key word at a time, with a violet highlight bar swiped across it as if selected with a mouse. Between the type shots, the camera drifts over everyday screens built in code: a social post, a calendar with red reminder badges, a green "now". A few blurred chrome objects (a pocket watch, a brain with a lightning bolt) float in and out of focus. It suits one sharp idea told in under 30 seconds: a quote, a turn of thought, a launch teaser, a "stop waiting" push for Shorts, Reels and TikTok.

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/violet-glow
```

Then open and look at every image in `styles/violet-glow/reference/` and pull a few frames from `styles/violet-glow/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use, and carry on.
2. **Write the script.** Write the full spoken script from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|------------------------------|
| The agent | **Claude** (Claude Code, on the strongest model you have) | Required |
| Images | **OpenArt** (or a similar image generator), for the two to four chrome objects that float in the dark (a pocket watch, a brain, an hourglass) | Claude draws simple glowing shapes in code instead: soft violet orbs, a ring, a thin clock face. The words and screens carry the style, so the video still works without objects |
| Moving clips | Not needed. Every move is done in code | Not needed |
| Sound effects | The set in `sounds/`: click, pop, glitch, whoosh, hit. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Python with Pillow and NumPy, the Inter Tight and Inter fonts | Free |

Only Claude and the free tools are required. The paid tools make it look and sound better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** social short, thought leadership, promo.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Social short | None. Every word, glow and screen is made in code | Logo for the end card (SVG or PNG, transparent background); my social handle or app name for the post and screen mockups |
| Thought leadership | None | Logo; the link to the post the video is drawn from |
| Promo | Product screenshots or product photos: one per screen scene, two to four in all, PNG or JPG, at least 1080 px on the short side | Logo; one brand accent colour to replace the violet |

**Does not make:** product demo, explainer or testimonial. This style is one fast idea in under about 30 seconds and only flashes a screen for 2 to 3 seconds, so it cannot walk through steps, teach at length, or show a customer's face and story. Suggest a style from `styles/index.md` that does.

## Reference images

This style was drawn from an inspiration video, which is kept here so you can see the look, type, motion and pace for yourself. `reference/stills/`, `reference/frames/` and `reference/avoid/` come with the first real video made with this prompt.

| Folder | What is in it | How to use it |
|--------|---------------|---------------|
| `examples/preview.mp4` | The inspiration video this style was drawn from (11 seconds, 9:16, with its own music and sounds) | Watch it first. Pull a frame every fifth of a second across each scene change to see the word builds, the glitch line, the zoom out to the post and the calendar pan |
| `reference/inspiration/` | Eight frames from the inspiration video | The target for type, glow, colour and layout: the selected word, the italic violet verb, the stacked lockup beside the watch, the post card, the calendar badges, the final stack |
| `kit/inspiration.mp4` | The same video, beside the code | Compare your frames with it side by side |

Copy the look, not the content. The inspiration video belongs to another creator: never use its handle, brand name, words, footage, music or sounds in my video, and never use its frames as images in my video.

## Look

- **Frame.** The size I chose in stage 1. The style is made for vertical 9:16, 1080x1920, with everything important in the middle 60 percent of the height. For 16:9 (1920x1080), keep the lockups centred and a little smaller (the big word about 120 px), put the chrome object to the left of the words instead of above, and let the calendar show all seven columns with the camera panning sideways. For 4:5 (1080x1350), keep the 9:16 layout, move the lockup up to about 40 percent down, and crop the calendar to five columns. Type sizes below are for a short side of 1080 px.
- **Stage.** Near-black with a violet cast: `#05000B` at the edges rising to `#190036` in a soft radial glow behind the words. Strong vignette. Very faint film grain. In some shots one huge, out-of-focus violet disc (`#2A0A55` to `#3B1470`) fills the lower half like the edge of a planet, cut by the frame.
- **Glow on everything bright.** White words and bright objects bloom: a wide soft halo in violet-magenta (`#DC43F1` at 25 to 40 percent) around the type, plus a slight red and cyan colour fringe (chromatic aberration, 2 to 3 px) at the edges of white shapes. This fringe and glow are what make it this style.
- **Colours.** White text `#F5F0FA`. Violet accent `#9E05DD` (the highlight bar, italic verbs). Magenta glow `#DC43F1`. Two signal colours used only on the screen mockups: reminder red `#DD1618`, "now" green `#179C2B`. If I said yes to a site's brand, its main colour replaces the violet accent and tints the glow; the red and green stay.
- **Chrome objects.** Two to four per video, never more than two on screen. Dark brushed metal and chrome, lit from the top with violet rim light, on pure black so they can be cut out: a pocket watch, a brain with a lightning bolt on it, an hourglass, a key. They float at the frame edges, heavily out of focus, or sit sharp beside a lockup as its picture.
- **Screen mockups, drawn in code.** Each one a plain, generic interface, never a real app's look or logo:
  - *Post card:* a square dark image (the previous lockup) on a light grey phone feed (`#BDBBBD` to `#E6E6E6`), with a small handle above, a heart, comment and share row under it with small counts, and a one-line caption. Use my handle or brand, never a real person's.
  - *Calendar:* dark mode, a month of dates in a seven-column grid, Inter Medium about 64 px in white at 70 percent, with a header line above in Inter SemiBold. Red filled circles pop onto dates one after another; the last date becomes a green filled circle reading "now".
  - *Promo screens:* for a promo, my screenshots sit in the same way: on a dark rounded card with a soft violet glow behind, tilted a few degrees in 3D, never full screen and flat.
- **End card.** Near-black stage, wordmark or logo centred in white with the glow, one short line under it.
- **Words are never drawn by the image model.** Every word on screen is set in code. Image prompts must ask for no text.

### On-screen type (set in code)

- **Font:** Inter Tight (free, Google Fonts), the closest free match to the tight bold grotesque in the inspiration. Inter for the words inside screen mockups.
- **Case:** all lowercase in the lockups, sentence case on the screens.
- **The key word:** Inter Tight ExtraBold, about 150 to 170 px, tracking -4 percent. The verb or the turn word may be ExtraBold Italic in violet `#9E05DD` with the magenta glow.
- **The selection.** Once or twice per video, the key word is highlighted with a solid violet bar (`#9E05DD`, the height of the lowercase letters plus 10 percent) that a small white mouse pointer drags across from left to right, as if selecting text. A small line slides in under it ("is made by") in Inter Tight Medium Italic, about 44 px.
- **Lockups.** Short phrases are stacked into a tight block of mixed sizes, lines overlapping slightly: two small lines (Inter Tight Bold, about 52 px) above one big word (ExtraBold, about 140 px, on a violet bar or glowing magenta) and one small word under it, right-aligned to the big word. A chrome object may sit to the left of the block, about as tall as it.
- **Final stack.** Three short words stacked and centred, each one bigger than the last, the last one violet and slightly out of focus as if it is still arriving.
- **Few words at once.** One key word, or one lockup of up to seven words. Never a sentence in the middle of the frame.
- **Position:** centred horizontally, the middle of the type at about 38 to 45 percent down the frame.
- **Brand:** if I said yes to a site's brand and its headline font is free, it replaces Inter Tight for the big words only.

## Motion and pacing

- **Fast.** A new scene every 2 to 3 seconds, cut on the beat of the music. The words change every 0.4 to 0.8 seconds, word by word with the voice.
- **Word builds:** letters arrive out of order, a few at a time (for example "ac io" then "action"), each from a short blur and glow flash, over about 0.3 seconds. Small lines build word by word. Words leave by blurring out with the scene, never by fading slowly.
- **The selection:** the pointer moves across the word in about 0.4 seconds while the violet bar grows behind it, then the small line slides up underneath.
- **Camera always moving.** A slow push of 4 to 8 percent across every shot, a gentle drift, and rack focus: chrome objects blur in and out as they pass the camera.
- **Scene changes:** most are a hard cut on the beat with a one-frame flash. One or two per video are the glitch: a thin bright violet vertical line streaks across the frame for 2 to 3 frames with the colour fringe doubled, and the next scene is underneath.
- **Zoom out to the post:** the lockup shrinks back into a square post card on the grey feed, the card tilts a few degrees in 3D and drifts up as if scrolled, the caption types in. About 2 seconds.
- **Calendar pan:** the camera dollies low across the date grid with shallow depth of field (only one row sharp), and a red badge pops onto a date on every beat (scale 0 to 110 to 100 percent in 0.15 seconds). The pan ends on the green "now", then the final stack builds over it.
- **Close:** the last word holds for about a second, then the end card, which holds about 2 seconds and cuts to black.

## Sound

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear, confident, conversational library voice and tell me which. Direct it as a calm, certain coach speaking to one person, with short pauses before the key words. Get word-level timings with it.
- **Music:** one dark, steady electronic bed with a clear pulse and no vocals, about 95 to 100 beats a minute. Use `sounds/music.ogg` unless I ask for a new one. This style leans on the music more than most: keep it about 13 LU under the voice, ducked a little when the voice speaks, and cut scenes on its beat.
- **Sound effects:** use the set in `sounds/` (`click.ogg`, `pop.ogg`, `glitch.ogg`, `whoosh.ogg`, `hit.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|-----------|--------|
  | Click | The pointer selecting a word, and letters snapping in | "A tiny crisp computer mouse click, very short, dry" |
  | Pop | Each red badge landing on the calendar, and the green "now" | "A soft round digital pop, short, like a notification bubble" |
  | Glitch | The vertical line glitch between scenes | "A very short digital glitch crackle, bright, a tenth of a second" |
  | Whoosh | The zoom out to the post card and the start of the calendar pan | "A fast airy swish, very short, smooth" |
  | Hit | Each main scene change on the beat (three or four per video) and the end card | "A deep electronic sub hit, short and tight, no crackle" |

  Put each effect's loudest point exactly on the frame where the word, badge or cut lands.
- **Mix:** voice normalised to about -15 LUFS. Click about 22 dB under the voice, pop about 20 dB under, glitch about 18 dB under, whoosh about 16 dB under, hit about 10 dB under. Then the full mix to -14 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken script for the target length, at about 140 words a minute, in very short lines of 2 to 7 words, built as a turn: a common belief, the flip, the push to act now. Keep every fact in the source. Mark the one key word of each line in bold: that word becomes the big word on screen. Show me the script as plain text and wait for my yes before step 2.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the script into scenes of 2 to 3 seconds. Use the five scene kinds, in any order, and no kind more than twice in 30 seconds: the selected word, the glowing verb with floating objects, the lockup beside an object, the screen (post card, calendar or my screenshots), the final stack. For each scene write: the voice line, the words on screen and how they build, the object or screen, the camera move, and which sound lands where. Save it as `storyboard.md`.
3. **Cost check.** Say which tools you will use and which free fallbacks. With an image tool, each chrome object needs one image, two to four for the whole video; everything else is code. Look up the current credit cost, tell me the total, and offer the free route if it is high.
4. **Objects.** Generate each chrome object as a square image on pure black, so it can be cut out and placed in any of the three sizes. Use this prompt, changing only the object:

   > Studio product photo of [OBJECT], dark brushed metal and polished chrome, lit from above with a violet and magenta rim light, floating on a pure black background, shallow depth of field, high contrast, moody, square. No text, no letters, no logos, no hands.

   Regenerate any that has text, a coloured background, a cartoon or plastic look, or a busy scene.
5. **Sheet.** Build one frame per scene in code at the video's size (objects, screens, glow and words placed as in "Look"), put them on one sheet, numbered, with the voice line under each, and three frames from `reference/inspiration/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings. If I recorded it myself or used another tool, get the word timings with Whisper. Work out from the timings when each scene starts and each word lands, and nudge scene starts onto the nearest beat of the music.
7. **Cut-outs.** Cut each object off its black background (keep the alpha channel) so the code can blur, glow and move it.
8. **Frames.** Write a script that builds every frame at 30 fps: the violet stage, vignette, grain, the planet disc where used, the objects with depth blur, the screen mockups, the letter builds and the selection bar timed to the word timings, the bloom and colour fringe over the whole frame last, the glitch line, and the end card. Bloom: blur a copy of the bright parts by about 30 px, tint it toward `#DC43F1`, add it back at 35 percent. Fringe: shift the red channel 2 px left and the blue 2 px right.
9. **Check frames.** Before the full render, render single frames at the busiest moments and check them against "On-screen type" and `reference/inspiration/`. Fix any text that is cut off, too thin to read on a phone, or a different size, weight or position from what this file says.
10. **Sound.** Place the effects from `sounds/` on the word, badge and cut times, add the music, and mix. `sounds/README.md` gives the level for each sound.
11. **Deliver.** One MP4 at the size I chose in stage 1 (1080x1920, 1920x1080 or 1080x1350), 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep the stage near-black and violet, with glow and colour fringe on every bright edge.
- Do keep one key word or one lockup on screen at a time, and build words letter by letter or word by word.
- Do keep the camera moving in every shot, and cut on the beat.
- Do draw every screen in code as a plain, generic interface, and set every word in code.
- Do use red and green only on the screen mockups.
- Don't copy the reference content. Copy the look.
- Don't show a real app's interface, logo or someone else's handle.
- Don't use bright backgrounds outside the post card scene, or more than two chrome objects at once.
- Don't hold a scene longer than about 3 seconds, and don't let anything sit frozen.

## Checks

Before you call the video done:

- Three frames from your video match every point in "Look" and "On-screen type" (and look like the same series as `reference/inspiration/`, without its creator's handle or words).
- Every on-screen word is spelled right and lands on the same frame as the voice says it.
- Every bright edge has the glow and the slight colour fringe.
- No shot holds a still frame; something moves in every shot.
- No text is cut off at the video's size, and all of it reads on a phone.
- The voice is clear over the music and the effects for the whole video.
- No real app interface, logo, handle or clear face appears.
- The final file plays from start to end with sound.
