# Violet Glow video style

A fast, vertical short in the dark. Bold white words glow on a near-black violet stage, one key word at a time, with a violet highlight bar swiped across it as if selected with a mouse. Between the type shots, the camera drifts over everyday screens built in code: a social post, a calendar with red reminder badges, a green "now". A few blurred chrome objects (a pocket watch, a brain with a lightning bolt) float in and out of focus. It suits one sharp idea told in under 30 seconds: a quote, a turn of thought, a launch teaser, a "stop waiting" push for Shorts, Reels and TikTok.

## At a glance

| | |
|---|---|
| **Good for** | Very short, punchy vertical videos (under about 30 seconds): one idea, a hook, a quick promo with a few screenshots. |
| **Not good for** | Product demos, longer explainers and testimonials. It flashes screens for only 2 to 3 seconds and can't teach at length. |
| **Best audience** | Social viewers on Shorts, Reels and TikTok: productivity, creator, tech and self-improvement content. Younger, mobile-first audiences. |
| **Pros** | Bold and glowing: stands out in a dark feed. Mostly drawn in code, so it is quick and cheap. Works with no assets at all for a short. |
| **Cons** | Only for short videos. Needs an image tool for the chrome objects. The dark violet look is strong and may not fit every brand. |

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

**General vibe (no screenshots):** social short and thought leadership need no screenshots: the post, calendar and app screens are generic, unbranded mockups built in code. A promo always needs my real screenshots or product photos.

**Does not make:** product demo, explainer or testimonial. This style is one fast idea in under about 30 seconds and only flashes a screen for 2 to 3 seconds, so it cannot walk through steps, teach at length, or show a customer's face and story. Suggest a style from `styles/index.md` that does.

## Reference images

This style was drawn from an inspiration video, which is kept here so you can see the look, type, motion and pace for yourself. `reference/stills/`, `reference/frames/` and `reference/avoid/` come with the first real video made with this prompt.

| Folder | What is in it | How to use it |
|--------|---------------|---------------|
| `examples/preview.mp4` | The inspiration video this style was drawn from (11 seconds, 9:16, with its own music and sounds) | Watch it first. Pull a frame every fifth of a second across each scene change to see the word builds, the light-bar wipe, the zoom out to the post and the calendar pan |
| `reference/inspiration/` | Ten frames from the inspiration video | The target for type, glow, colour and layout: the selected word, the italic violet verb, the stacked lockup beside the watch, the post card, the calendar badges, the final stack |
| `kit/inspiration.mp4` | The same video, beside the code | Compare your frames with it side by side |

The video in `examples/preview.mp4` is the source of truth. The key frames in `examples/keyframes/` are supporting context: look at them whenever you make or judge a still or a shot, so the result matches the video's look as closely as possible. Where a key frame and the video differ, go by the video.

Copy the look, not the content. The inspiration video belongs to another creator: never use its handle, brand name, words, footage, music or sounds in my video, and never use its frames as images in my video.

## Look

- **Frame.** The size I chose in stage 1. The style is made for vertical 9:16, 1080x1920, with everything important in the middle 60 percent of the height. For 16:9 (1920x1080), keep the lockups centred and a little smaller (the big word about 120 px), put the chrome object to the left of the words instead of above, and let the calendar show all seven columns with the camera panning sideways. For 4:5 (1080x1350), keep the 9:16 layout, move the lockup up to about 40 percent down, and crop the calendar to five columns. Type sizes below are for a short side of 1080 px.
- **Stage.** Near-black with a violet cast: `#05000B` at the edges rising to `#190036` in a soft radial glow behind the words. Strong vignette. Very faint film grain. In the opening scenes one huge, dark violet sphere (`#2A0A55` to `#3B1470`, with a darker shadow rim on its right edge) fills the lower half like the edge of a planet, cut by the frame. It drifts slowly down and to the left across the shot, so the stage never sits still, and it stays in place when the words change on top of it.
- **Glow on everything bright.** White words and bright objects bloom: a wide soft halo in violet-magenta (`#DC43F1` at 25 to 40 percent) around the type, plus a slight red and cyan colour fringe (chromatic aberration, 2 to 3 px) at the edges of white shapes. This fringe and glow are what make it this style.
- **Colours.** White text `#F5F0FA`. Violet accent `#9E05DD` (the highlight bar, italic verbs). Magenta glow `#DC43F1`. Two signal colours used only on the screen mockups: reminder red `#DD1618`, "now" green `#179C2B`. If I said yes to a site's brand, its main colour replaces the violet accent and tints the glow; the red and green stay.
- **Chrome objects.** Two to four per video, never more than two on screen. Dark brushed metal and chrome, lit from the top with violet rim light, on pure black so they can be cut out: a pocket watch, a brain with a lightning bolt on it, an hourglass, a key. They float at the frame edges, heavily out of focus, or sit sharp beside a lockup as its picture.
- **Screen mockups, drawn in code.** Each one a plain, generic interface, never a real app's look or logo:
  - *Post card:* a square dark image with rounded corners (the previous lockup) on a light grey phone feed (`#BDBBBD` to `#E6E6E6`, darker at the corners), with a small handle above and a three-dot menu, a heart, comment and share row under it with small counts, and a one-line caption that types in word by word and wraps onto a second line. The whole scene has faint horizontal scan lines and a slight colour fringe, as if a phone screen were filmed up close. Use my handle or brand, never a real person's.
  - *Calendar:* dark mode, a month of dates in a seven-column grid, Inter Medium about 64 px in white at 70 percent, with a header line above in Inter SemiBold (about 48 px) under a thin grey rule. Today's date starts as a white filled circle with a dark number. Red filled circles pop onto dates one after another; the last slot after the month's final date becomes a green filled circle reading "now". Only the row the camera is on is sharp; rows above and below fall off into blur.
  - *Promo screens:* for a promo, my screenshots sit in the same way: on a dark rounded card with a soft violet glow behind, tilted a few degrees in 3D, never full screen and flat.
- **End card.** Near-black stage, wordmark or logo centred in white with the glow, one short line under it.
- **Words are never drawn by the image model.** Every word on screen is set in code. Image prompts must ask for no text.

### On-screen type (set in code)

- **Font:** Inter Tight (free, Google Fonts), the closest free match to the tight bold grotesque in the inspiration. Inter for the words inside screen mockups.
- **Case:** all lowercase in the lockups, sentence case on the screens.
- **The key word:** Inter Tight ExtraBold, about 150 to 170 px, tracking -4 percent. The verb or the turn word may be ExtraBold Italic in violet `#9E05DD` with the magenta glow.
- **The selection.** Once or twice per video, the key word is highlighted with a solid violet bar (`#9E05DD`) that covers the top two thirds of the lowercase letters, so the bottoms of the letters show white below it, the way a text selection sits a little high. A small white mouse pointer drags it from left to right, as if selecting text. A small line slides in under it ("is made by") in Inter Tight Medium Italic, about 44 px, one word at a time.
- **Lockups.** Short phrases are stacked into a tight block of mixed sizes, lines overlapping slightly: two small lines (Inter Tight Bold, about 52 px) above one big word (ExtraBold, about 140 px, on a violet bar or glowing magenta) and one small word under it, right-aligned to the big word. A chrome object may sit to the left of the block, about as tall as it.
- **Final stack.** Three short words stacked and centred, overlapping a little, each one bigger than the last: the first about 90 px, the second about 130 px, both white with a strong colour fringe; the third about 170 px, violet `#5B1E86` to `#9E05DD`, out of focus as if it is still arriving. It builds over the last screen (the green "now"), which blurs out behind it.
- **Few words at once.** One key word, or one lockup of up to seven words. Never a sentence in the middle of the frame.
- **Position:** centred horizontally, the middle of the type at about 38 to 45 percent down the frame.
- **Brand:** if I said yes to a site's brand and its headline font is free, it replaces Inter Tight for the big words only.

## Motion and pacing

- **Fast, but scenes run longer than the words.** A new scene every 2 to 3 seconds; inside a scene a new word or word group lands every 0.2 to 0.4 seconds, word by word with the voice. Background, objects and camera keep moving through word changes, so a word change is never a cut.
- **How the inspiration is timed** (11 seconds; use it as the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0.0 to 1.0 s | Pointer appears; the key word builds out of a blur; the violet bar grows under the pointer; the small line arrives under it one word at a time |
  | 1.0 to 2.0 s | Same stage and sphere, new word: the italic violet verb builds letter by letter, out of order, while blurred chrome objects drift past the edges |
  | 2.0 to 2.6 s | Light-bar wipe to the next scene |
  | 2.3 to 3.3 s | Lockup builds beside the object, one word every 0.15 to 0.25 s; the big word arrives grey, then snaps to white on its magenta bar |
  | 3.3 to 4.4 s | Lockup holds, glowing and drifting |
  | 4.4 to 7.1 s | Zoom out to the post card; the card tilts and drifts up while the caption types in |
  | 7.17 s | Hard cut to the calendar |
  | 7.2 to 9.8 s | Header builds word by word, then the camera pans down and right across the dates while red badges pop on |
  | 9.8 to 11.0 s | Green "now" badge, then the final stack builds over it |

- **Word builds:** each word arrives out of a short blur (about 12 px to 0) with a glow flash, dim grey first and full white about 0.1 seconds later. Key words may build letter by letter, out of order (for example "ac io" then "action"), over about 0.4 seconds. Words leave with the scene, never by fading slowly.
- **The selection:** the pointer appears a beat before the word, then moves across the word in about 0.4 seconds while the violet bar grows behind it; the small line builds underneath one word at a time.
- **Camera always moving.** A slow push of 4 to 8 percent across every shot, a gentle drift, and rack focus: chrome objects blur in and out as they pass the camera.
- **The light-bar wipe:** the main transition, once or twice per video. A vertical bar of violet light (about one eighth of the frame wide, with a bright thin core and a soft violet haze) sweeps across the frame from left to right in about 0.5 seconds. Left of the bar is the new scene, right of it the old one, and the colour fringe doubles inside the bar.
- **Zoom out to the post:** the lockup frame flashes a little brighter for two or three frames, then shrinks into a rounded square card as the grey feed appears around it, in about 0.3 seconds. The card then tilts a few degrees in 3D (one side nearer) and drifts up slowly while the handle, counts and caption arrive. About 2.5 seconds in all.
- **Hard cuts:** into and out of a screen scene, cut on the beat with no flash.
- **Calendar pan:** the header builds word by word over the first half second. Then the camera pans steadily down and to the right across the grid, keeping the active row sharp, and a red badge pops onto a date about every 0.2 seconds (scale 0 to 110 to 100 percent in 0.1 seconds, with a red glow). The pan ends on the green "now" badge, which pops in bigger, then the final stack builds over it.
- **Close:** the last word holds for about a second, then the end card, which holds about 2 seconds and cuts to black.

## Sound

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear, confident, conversational library voice and tell me which. Direct it as a calm, certain coach speaking to one person, with short pauses before the key words. Get word-level timings with it.
- **Music:** one dark, steady electronic bed with a clear pulse and no vocals, about 95 to 100 beats a minute. Use `sounds/music.ogg` unless I ask for a new one. This style leans on the music more than most: keep it about 13 LU under the voice, ducked a little when the voice speaks, and cut scenes on its beat.
- **Sound effects:** use the set in `sounds/` (`click.ogg`, `pop.ogg`, `glitch.ogg`, `whoosh.ogg`, `hit.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|-----------|--------|
  | Click | The pointer selecting a word (three quick clicks about 0.3 s apart in the first second of the inspiration), and letters snapping in | "A tiny crisp computer mouse click, very short, dry" |
  | Pop | Every second or third red badge on the calendar (on the beat, not on every badge), and the green "now" | "A soft round digital pop, short, like a notification bubble" |
  | Glitch | The light-bar wipe, as the bar enters | "A very short digital glitch crackle, bright, a tenth of a second" |
  | Whoosh | The zoom out to the post card, and the light-bar wipe as it crosses | "A fast airy swish, very short, smooth" |
  | Hit | Each main scene change on the beat (in the inspiration at about 2.35, 4.6, 7.17 and 10.25 s: the wipe, the zoom out, the cut to the calendar and the first word of the final stack) and the end card | "A deep electronic sub hit, short and tight, no crackle" |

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
8. **Frames.** Write a script that builds every frame at 30 fps: the violet stage, vignette, grain, the planet disc where used, the objects with depth blur, the screen mockups, the letter builds and the selection bar timed to the word timings, the bloom and colour fringe over the whole frame last, the light-bar wipe, and the end card. Bloom: blur a copy of the bright parts by about 30 px, tint it toward `#DC43F1`, add it back at 35 percent. Fringe: shift the red channel 2 px left and the blue 2 px right.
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
