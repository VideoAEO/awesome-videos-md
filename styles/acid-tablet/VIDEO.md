# Acid Tablet video style

A loud vertical reel in three colours: acid lime, black and signal red. A black tablet floats in the middle of the frame and every beat something new shows inside it: a lime block with a big percentage counting up, a black and white macro photo (an eye, a pair of glasses), a red block with a black face in profile. Behind the tablet, huge black numerals bleed off the lime page, and every cut swaps the whole page between lime, black and a full-bleed photo. It suits a short, punchy message with one number at its heart.

> **Credit.** This style is inspired by a vertical reel by another creator. All credit for the original video goes to its creator. This file describes the editing style in our own words. It is not a 1:1 copy of that video, and videos made with it won't be either.



## At a glance

| | |
|---|---|
| **Good for** | Vertical social shorts and teaser promos built around one number or a countdown (a growth figure, a launch date, a percentage). Thought-leadership hooks with one bold claim. |
| **Not good for** | Product demos, long explainers and testimonials: the frame holds one tiny screen and cuts every half second, so it can't walk through steps or carry a quote. |
| **Best audience** | Social viewers on Shorts, Reels and TikTok who like loud, design-led edits: creators, agencies, fashion, culture, tech launches. |
| **Pros** | Instantly recognisable: three colours and one object. Beat-cut energy without any 3D. Mostly drawn in code, so it is cheap to change. |
| **Cons** | Tiring past about 30 seconds. The black and white macro photos need an image tool (or your own photos) to look right. Lime and red are hard to read with small text, so words stay big and few. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/acid-tablet
```

Then open and look at every image in `styles/acid-tablet/reference/` and pull a few frames from `styles/acid-tablet/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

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
| Black and white macro photos | **OpenArt** (or a similar image generator): extreme close-ups of an eye, glasses, a hand, a face in profile, in black and white | Your own black and white photos, or flat black silhouettes on red drawn in code. The video loses the tactile photo texture between the flat colour beats |
| Face silhouettes on red | **Code**: cut the subject out of a photo (rembg), fill it solid black, place it on a red block | Free |
| Sound effects | The set in `sounds/`: tick, hit, swish, glitch. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, and the free font named under "Look" | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** social short, promo (teaser), thought leadership, explainer (short).

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Social short | None | A logo; one number that matters to the message |
| Promo | A logo (SVG or transparent PNG) and the real figures for every number shown. One to three product screenshots (1080 px+ on the short side) if the product is shown inside the tablet | Product photos for the macro beats |
| Thought leadership | None; the source link if there is one | A logo; a portrait photo for the red silhouette beat (any size, it becomes solid black) |
| Explainer | None | Own screenshots to show inside the tablet; a logo |

**General vibe (no screenshots):** Every type here can be made without screenshots: the tablet shows the style's own beats (lime counter blocks, macro photos, red silhouettes) instead of a product screen. Only a promo that shows the product needs real screenshots.

**Does not make:** product demo (no room to show steps) and testimonial (no space for a quote or a face that reads as a real customer). Suggest a style from `styles/index.md` that does.

## Reference images

This style was drawn from an inspiration video, which is kept here so you can see the look, motion, pace and sound for yourself. `reference/stills/`, `reference/avoid/` and an example made with this prompt come later.

| Folder | What is in it | How to use it |
|--------|---------------|---------------|
| `examples/preview.mp4` | The inspiration video this style was drawn from (10.4 second vertical reel, 9:16, 720x1280, 30 fps, with its own music) | Watch it first, start to end. It is the source of truth for the look, the motion and the pacing |
| `examples/keyframes/` | Six key frames, one per scene: the lime counter block at 4% over the giant numeral (0.5 s), the full-width lime block at 104% (2.0 s), the tablet on lime with the counter at 107% (2.5 s), the red block with a black profile silhouette (5.0 s), the black and white eye macro with the tablet (6.5 s), the count-down at 6% on lime (9.5 s) | Check every still and shot you make against them |
| `reference/inspiration/` | 10 frames across the whole video, named by their time in seconds | The target for colours, shapes, light and layout |
| `reference/frames/` | 3 frames with words on screen | The target for type: size, weight, placement and how few words there are |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

Copy the look, not the content. The inspiration video belongs to someone else: never use its logo, wordmark, names, words, figures, footage, music or sounds in my video, and never use its frames as images in my video.

## Look

- **Frame.** Made for 9:16, 1080x1920. The tablet sits centred, about 70 percent of the width. For 16:9 (1920x1080) put the tablet on the right third, standing tall, and run the giant numerals across the left two thirds. For 4:5 (1080x1350) keep the 9:16 layout with the tablet at about 62 percent of the width. Sizes below are for 1080x1920; scale them to the short side.
- **Three colours only.** Acid lime `#DBFF0A`, black `#010002`, signal red `#F5312A`. Photos are pure black and white. No gradients, no glow, no other colour. If I said yes to a site's brand, its brightest colour can replace lime only if it is just as loud; red stays as the accent.
- **Pages.** Each beat is one of four full-frame pages: lime with giant black numerals bleeding off the edges; plain black; a full-bleed black and white macro photo (an eye, an iris, lenses), softly blurred; or black with a red block behind a silhouette.
- **The tablet.** A black tablet with a thin dark grey bezel `#2A2A2E` and rounded corners (about 4 percent of its width), always upright and flat to camera. Inside it, on black: a lime block (about half the screen width) with a percentage in black, or a small macro photo, or a red block with a black face in profile. Small blocks overlap: a lime counter block top left, a photo in the middle, a red silhouette tile bottom right.
- **Giant numerals.** Black outline-free numerals (about 900 px tall) behind the tablet on the lime page, cut off by the frame edge so only part of each digit shows. They show the same figure as the counter.
- **Footer mark.** A small, softened wordmark or number at the bottom centre (about 50 px tall, 30 percent opacity) on every page. Use my logo or the video's key number; never the inspiration's mark.
- **Photos.** Black and white, high contrast, very close: an eye with lashes, the edge of glasses, a lens reflection, a profile face. Never a full, recognisable person. The silhouettes are solid black shapes on red.
- **Words are never drawn by the image model.** Every word and number on screen is set in code. Image prompts must ask for no text.

### On-screen type (set in code)

- **Font:** Space Mono (free, Google Fonts) for every number and word, Regular. It gives the counter its technical feel. If I said yes to a site's brand and its font is a free monospace, use that instead.
- **Counter in the lime block:** about 120 px, black, left aligned, sitting on the block's bottom edge. On the full-width lime page it grows to about 300 px.
- **Giant numerals:** Inter Black or Archivo Black (free), about 900 px, black, partly off frame.
- **Other words:** at most two or three words on screen at once, about 90 px, Space Mono, black on lime or lime on black. Never red text.
- **Labels:** tiny all-caps labels (about 22 px, letter-spaced) may sit at the very top edge, like a print mark.

## Motion and pacing

- **Cut on every beat.** The music is about 112 beats a minute in the inspiration and the cuts land on the half beats: a new page or a new thing inside the tablet about every 0.3 to 0.6 seconds. There are 23 hits in 10.4 seconds.
- **The counter never sits still.** The percentage counts up (4%, 84%, 98%, 104%, 107%, 108%) and later counts down (106%, 94%, 6%, 1%), one new value per beat. It is allowed to pass 100%.
- **The tablet moves on the cut, not between cuts.** On each beat it jumps to a new size or position (a small step in or out, 5 to 15 percent), then holds dead still. No floating, no wobble.
- **Pages swap hard.** Lime to black to photo with a straight cut on the beat. One soft move only: a fast blur-in when a macro photo first appears (about 4 frames).
- **Zoom through the tablet.** Once or twice, push fast into the tablet until its black screen becomes the next page (about 6 frames).
- **How the inspiration is timed** (10.4 seconds, the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 3.5 s | Lime pages with giant numerals; the counter climbs 4% to 108% inside the tablet, one value per beat; a macro glasses photo flashes in between |
  | 3.5 to 6 s | Black pages: the red block with a black face in profile appears in the tablet, then fills more of the frame |
  | 6 to 8 s | Full-bleed black and white macro of an eye and glasses; the tablet shows the same photo smaller |
  | 8 to 10.4 s | Lime counter blocks return and count down (106%, 94%, 6%, 1%); end on lime with the tablet and a giant numeral |

## Sound

I could not listen to the inspiration's audio. What is below comes from its loudness peaks matched to the frames, and the sounds in `sounds/` were picked by their descriptions and levels, not by ear.

- **Voice:** one take for the whole script (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear library voice and tell me which. Get word-level timings with it. Direct it as quick and confident, a little dry. The music carries this style, so keep the script short: about 150 words a minute, short lines, room for the beat.
- **Music:** one driving house or electronic beat with a hard kick, no vocals. Use `sounds/music.ogg` (60 seconds) unless I ask for a new one. It sits high: about 8 LU under the voice, and every cut lands on its beat.
- **Sound effects:** a few small sounds, each on the exact frame of the thing it marks. Use the set in `sounds/` (`tick.ogg`, `hit.ogg`, `swish.ogg`, `glitch.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Tick | Each new counter value, each tablet jump | "A short dry digital tick, tight, no tail" |
  | Hit | A page swap to a new colour on a strong beat, the counter passing 100% | "A short metallic hit, punchy, very little tail" |
  | Swish | A push through the tablet, a photo blurring in | "A very short fast air swish" |
  | Glitch | The red silhouette beat appearing, the final count-down | "A tiny digital glitch stutter, three quick blips" |

- **Mix:** voice normalised to about -16 LUFS. Tick about 22 dB under, hit about 16 dB under, swish about 18 dB under, glitch about 20 dB under (under the voice). Then the full mix to -14 LUFS with a true peak of -1.5 dB. With no voice, set the music to about -16 LUFS and keep the effects at the same distance under it.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken script at about 150 words a minute, 15 to 40 seconds long. Build it around one number: the hook states it, the middle gives two or three short reasons or beats, the end lands the number again with the call to action. Keep every fact in the source. Under each line, note the beat it lands on and what the tablet shows (counter, photo or silhouette). Show me the script as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the script into beats of 0.3 to 0.6 seconds, grouped by line. For each beat give: the page (lime, black, photo or red), what is inside the tablet, the counter value if any, the tablet's size and position, and which sound lands. Save it as `storyboard.md`.
3. **Cost check.** Say which tools you will use and which free fallbacks. Look up the current credit cost of any paid tool, tell me the total, and offer the free route if it is high.
4. **Macro photos.** Generate each macro photo in black and white. Give two or three frames from `reference/inspiration/` to the image tool as a style reference. Use this prompt, changing only the subject:

   > Extreme close-up black and white photograph of [SUBJECT, e.g. a human eye with long lashes seen through thin round glasses], high contrast, soft grain, shallow depth of field, dark background. No text, no letters, no logos, no colour.

   For each silhouette, generate a profile portrait, cut it out with rembg and fill it solid black. Regenerate any photo with colour, text or a full recognisable face.
5. **Sheet.** Build one frame per shot at the video's size with the words on, put them on one sheet, numbered, with the voice line and the transition under each, and three frames from `reference/inspiration/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings (skip if I chose no voice). If I recorded it myself or used another tool, get the word timings with Whisper. Work out when each shot starts and nudge the changes onto the nearest beat of the music.
7. **Frames.** Build every beat at 30 fps in code, starting from `kit/acid.py` (pages, tablet, counter block, giant numerals). Put each cut exactly on a beat of the music (get the beat times with a beat tracker or from the music's tempo). Hold every element dead still between cuts.
8. **Check frames.** Before the full render, render single frames at the busiest moments and compare them with `examples/keyframes/` and `reference/`. Fix any colour that is not lime, black, red or grey photo; any counter that does not change on its beat; any text under 60 px; any element that drifts between cuts.
9. **Sound.** Place the effects from `sounds/` on their frames, add the music, and mix. `sounds/README.md` gives the level for each sound.
10. **Deliver.** One MP4 at the size I chose in stage 1 (1920x1080, 1080x1920 or 1080x1350), 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep to three colours and black and white photos.
- Do cut on the beat, every half beat in the busy parts.
- Do let one number run the whole video and keep counting.
- Do keep the tablet upright and flat to camera.
- Don't add gradients, glow, shadows or 3D tilt.
- Don't put more than three words on screen at once.
- Don't show a full recognisable face; only macro details and black silhouettes.
- Don't copy the inspiration's footer mark, figures or photos. Copy the look.

## Checks

Before you call the video done:

- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without the inspiration's logo, names, words or figures.
- Every page is lime, black, a black and white photo, or black with red. No other colour.
- The counter changes on its beats and every value is right.
- Every cut lands on a beat of the music (check five at random against the waveform).
- Every on-screen word is spelled right, and no text is cut off at the video's size.
- The voice (if any) is clear over the music and effects for the whole video.
- The final file plays from start to end with sound.
