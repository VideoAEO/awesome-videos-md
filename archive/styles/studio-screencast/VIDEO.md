# Studio Screencast video style

A plain-spoken, long-form software tutorial where the real screen carries the video and the edit stays out of the way. A presenter in a dark, warm studio opens the video with the product's name big and white across their chest, a 9-second "here's what you'll build" preview flicks through the finished results inset on a grey mat, and then the screen takes over: full-bleed, square-on light-mode recordings that run for a minute or more at a time with a soft yellow spot under the cursor and nothing drawn on top. When the voice names a file, that file's window swings in from the right in 3D, settles, and swings away again. The presenter comes back full frame for a few seconds between sections and closes with a red-slashed follow strip. No callouts, no captions, no chapter cards, no face bubble.

> **Credit.** This style is inspired by [How to Use Gemini for Business](https://www.youtube.com/watch?v=yP1itqkFJEY) by Kevin Stratvert. All credit for the original video goes to them. This file describes the editing style in our own words. It is not a 1:1 copy of that video, and videos made with it won't be either.



## At a glance

| | |
|---|---|
| **Good for** | Long product tutorials and "do this with me" demos, 6 to 15 minutes, where the result on screen is the payoff: AI assistants, spreadsheets, docs, admin panels. Sponsored or partner tutorials of one product. |
| **Not good for** | Short promos and social shorts, talking-head opinion pieces, anything with little to show on screen, or a dense how-to where the viewer must be told exactly where to look (use Callout Walkthrough). |
| **Best audience** | Office workers, small-business owners and team leads who want to watch a tool do a real job start to finish and then copy it. |
| **Pros** | The cheapest presenter style to edit: no graphics per step, just recordings, a cursor spot and a few fly-ins. Feels honest because the real product is on screen almost all the time. Light on HeyGen: the face is about 15% of the runtime. |
| **Cons** | Lives or dies on clean, rehearsed recordings with no dead time. Little to hold attention except the voice and what happens on screen, so it needs a strong script and real results. Small UI text is hard to read on a phone. |

**How it differs from its neighbours.** Callout Walkthrough points at things (outlined boxes, caption cards, pills, chapter cards, a face card in the corner). Corner Sweep wraps the content in designed cards (blue sweep, bullet cards, numbered chapters, the screen in a blue frame with a face bubble). Studio Screencast does neither: the screen is shown raw and full frame, the face is only ever full frame on its own, and the only added pieces are the cursor spot, the file fly-in, the cold-open preview mat, the wordmark and the follow strip. If you find yourself adding a box, a caption or a card, you are in the wrong style.

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/studio-screencast
```

Then open and look at every image in `styles/studio-screencast/reference/` and pull a few frames from `styles/studio-screencast/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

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
| Screen recordings | **My own screen recordings** of every step, 1920x1080 (or 2560x1440 scaled down), light mode, browser zoom at 110 to 125% so text reads on a phone, cursor visible, notifications off | Required for product demo and promo; for an explainer in general vibe, clean generic screens drawn with `kit/screencast.py` |
| Cursor spot, file fly-ins, cold-open mat, wordmark, follow strip | **Python with Pillow and NumPy** (`kit/screencast.py`). Picked because every piece is a few exact, repeatable moves | Required, free |
| Presenter face | **HeyGen** Avatar 6 at 1080p: my own digital twin, on a dark, warm studio background, for the face share I picked (see "Presenter") | Film yourself in a dim room with one warm lamp behind, or leave the face out: open on the wordmark over a dark plate and go straight to the preview. The video loses the trusted-guide feel |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed, with word timings. HeyGen gets this same audio so the lips match | Record the script yourself, or use any text-to-speech you have; get word timings with Whisper |
| Sound effects | The set in `sounds/`: click, swish, open. Included, CC0 | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`, only under the cold open and the outro. Included, CC0 | Already included |
| Assembly | **ffmpeg** (cuts, speed-ups, mix with `kit/mix.py`, encode) and Inter (free, Google Fonts) | Required, free |

Only Claude and the free tools are required. HeyGen is the one paid tool that matters, and because the face is only about 15% of this style, it costs less here than in face-led styles.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** product demo, explainer (including tutorials), promo.

| Type | Required assets (how many, what size) | Optional assets |
|---|---|---|
| Product demo | A screen recording of every step in the script, in order, 1920x1080 or larger, light mode, cursor visible; the product logo (SVG or PNG at least 400 px); a screenshot of every file the voice names (for the fly-ins) | My social handle for the follow strip |
| Explainer (tutorial) | Screen recordings if I want to show my product (as above); otherwise none, see "General vibe" | Logo, handle |
| Promo | Four to six recordings of finished results (5 to 15 s each) for the cold-open preview, plus the recordings for the steps shown, and the logo | Call to action for the follow strip |

**General vibe (no screenshots):** an explainer can be built with no real product: `generic_app()` and `generic_doc()` in `kit/screencast.py` draw a clean, unbranded light-mode assistant app (prompt box on a pale blue glow, suggestions) and document windows, and the cursor moves are scripted in code. A product demo or promo always needs my real recordings: never invent a screen for a real product.

**Presenter:** the presenter is my HeyGen twin, always full frame on its own, never as a card or bubble over the screen. This is a screen-led style, not a face-led one: the source shows the face for about 15% of an 8 to 9 minute video, in nine spots. Ask me in stage 1 how much face I want, with the rough HeyGen cost of each (check HeyGen's current per-minute price first; the face share times the video length):

| Choice | Face share | Where the spots go | Good when |
|---|---|---|---|
| Light (recommended, as the source) | about 15% | a 6 to 9 s open, one 3 to 10 s spot between each section, a 6 to 12 s close | most tutorials; cheapest |
| Medium | about 25% | as Light, plus a 10 to 20 s spot to explain the "why" before the hardest step | the viewer needs convincing, not just showing |
| Heavy | 40% or more | long talking spots between short screen runs | the person is the draw; consider Corner Sweep or a face-led style instead |
| None | 0% | open on the wordmark over a dark plate | no HeyGen; the style still works, flatter |

The first face spot is always in the first 10 seconds. Leave the face the moment the spoken line ends (measure end of speech on the audio). This style is screen-share heavy: tell me in stage 1 it works best with my own screen recordings.

**Does not make:** thought leadership, testimonial and social short (there is nothing to show on screen, or the screens are too detailed for a phone). Suggest a style from `styles/index.md` that does.

## Reference images

This style was added from a creator's 8 minute 52 second YouTube tutorial of an AI assistant. Nothing in this folder was made with the prompt yet: the example is a 47 second reel cut from that video.

| Folder | What is in it | How to use it |
|---|---|---|
| `examples/preview.mp4` | A 47 second reel of the source, 16:9, 720p, with its own voice: the cold open with the wordmark (0 to 9 s), the 7 s preview on the grey mat (9 to 16 s), a full-bleed prompt screen with the cursor spot (16 to 22 s), two file fly-ins (22 to 28.5 s), a mid-video face spot (28.5 to 33.5 s), the finished result on screen (33.5 to 39.5 s), the close with the follow strip (39.5 to 47.5 s) | Watch it first, start to end. It shows every move of the style. Copy how it is edited, never what it says |
| `examples/keyframes/` | Eight frames from the reel, one per move (`01` to `08` at 2, 6, 12, 19, 25.5, 30, 36 and 45 s) | Check every still you make against them |
| `reference/frames/` | Thirteen frames from across the whole source video, in order: `01` wordmark (0:04), `02` preview mat (0:12), `03` prompt screen with cursor spot (0:45), `04` and `05` settings list then a file window swinging in (2:34, 2:58), `06` a spreadsheet window settled with its shadow (3:00), `07` face spot mid-video (4:04), `08` a long answer, full bleed (5:00), `09` face spot late (6:20), `10` a second prompt screen (6:35), `11` the result, a spreadsheet in a side panel (8:06), `12` the result, a slide deck (8:20), `13` the follow strip (8:47) | The target for how raw the screens stay, how big the cursor spot is, how far the fly-in turns, and how the face spots look across a long video |

The video in `examples/preview.mp4` is the source of truth. The frames are supporting context. Where a frame and the video differ, go by the video.

**Copy the look, not the content.** Every frame here comes from another creator's video. Never put them, their words, their channel name, their logo, their face or their set in a video: build your own with the kit and use my own face, product and handle.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080: screens fill the frame edge to edge; the presenter is centred, chest up, with room above the head. For 9:16 (1080x1920), crop each recording to the column where the action is (record at 125% browser zoom so it stays readable) and crop the presenter to head and shoulders; fly-ins take 90% of the width; the follow strip sits above the bottom 15%. For 4:5 (1080x1350), crop recordings to the middle 4:5 and fly-ins take 80% of the width. Sizes below are for 1920x1080.
- **The studio (face spots).** Low-key and warm: near-black wall of dark shelves with a few small props, one round practical lamp glowing warm (about `#FFE6A8`) in the upper left, a pale chair back, the presenter in a plain dark navy or black T-shirt `#1B2233`, lit softly from the front, hands visible and moving. The frame is dark overall (average brightness about 15% of white). HeyGen background: a dark, warm studio like this, never a bright room.
- **The screen (most of the video).** Full bleed and square on: the recording is the frame, light mode (`#F9F9FA` backgrounds, near-black text `#1F1F1F`), the app's own colours only. Nothing is drawn over it except the cursor spot. No zooms and no pans: the source never pushes in. Movement comes from what happens inside the screen (typing, results streaming in, scrolling, a page opening) and from cutting between views.
- **The cursor spot.** A soft, solid yellow disc `#F6F58A` at about 75% opacity, about 40 px across, centred on the cursor tip, under the cursor. On a click it swells to 1.4 times and eases back in 0.35 s. It is on for the whole screen part, every screen.
- **The prompt glow.** When the app's own prompt box sits on a pale blue cloud (`#C4DCF8` fading to the page white), keep it; in a general-vibe app, `generic_app()` draws it. Do not add a glow to a product that has none.
- **The file fly-in.** When the voice names a file ("this spreadsheet", "the feedback doc"), its window appears over the screen: it enters from the right edge turned about 9 degrees and leaned back in 3D, slightly curved, travels in and settles flat at about 66% of the frame width, a little right of centre, with a big soft shadow (blur about 40 px, about 38% black, 18 px down). The screen behind is not dimmed. It holds for 1.5 to 3 s, then swings out toward the bottom left. Two in a row can follow each other (the second enters as the first leaves).
- **The cold-open preview.** After the first face spot, five to seven clips of finished results, each about 1.3 s: the recording at 90% size, centred, square corners, on a flat grey mat `#616161`, with the channel or product name repeated in small bold grey capitals `#8A8A8A` along the top margin (about 26 px). Hard cuts between clips, no sound per cut.
- **The wordmark.** Once, about 3 s into the open: the product's logo and name in big white type (about 130 px, Inter Medium, or the brand's own font), centred across the presenter's chest at about 70% down the frame, with a soft dark shadow. It stays 4 to 6 s.
- **The follow strip.** Over the last face spot, bottom left: a dark see-through bar (black at about 45%), a red slash `#E3262B` at each end, a row of small white social icons, and "FOLLOW @HANDLE" in white Inter Bold capitals.
- **What is never there.** No captions or subtitles burned in, no outlined boxes, arrows or callout cards, no pills or labels, no chapter or title cards, no lower thirds with names except the follow strip, no face card over the screen, no zoom on the screen, no stickers or emoji.
- **Colour count.** The product's own colours plus white, near-black, the grey mat, the yellow spot and the strip's red.

### On-screen type (set in code)

- **Font:** Inter (free) for the wordmark if the brand has no font, the mat strip and the follow strip. Every other word on screen is the product's own.
- **Sizes (1920x1080):** wordmark about 130 px Medium white; mat strip about 26 px Bold capitals `#8A8A8A`; follow strip about 44 px Bold capitals white.
- At most one added line of words on screen at any time, and none during the screen parts.

## Motion and pacing

Measured on the full 8 minute 52 second source:

- **Few cuts, long takes.** 16 hard cuts in the whole video: about one every 33 seconds. Screen takes run 40 to 100 seconds unbroken. The cold open is the only fast part.
- **Face spots.** Nine, about 80 seconds in all (15%): 0:00 to 0:09 (open), 0:18 to 0:24 and 0:28 to 0:38 (after the preview), then one at each section break (2:12, 4:01, 5:46, 6:17, 7:05, each 2 to 16 s) and 8:38 to the end. Every move between face and screen is a hard cut.
- **The open.** Face 0 to 9 s (wordmark lands at about 3 s, holds to about 8 s), preview mat 9 to 18 s (seven clips), face again, then the first screen.
- **Inside a screen take.** Typing and waiting are sped up 2 to 4 times so text appears briskly; a result streaming in plays at real speed while the voice reads it; scrolling is smooth and steady. Between two views of the same app, a hard cut, timed to the end of a sentence.
- **Fly-ins.** Enter 0.5 s (ease out), hold 1.5 to 3 s perfectly still, leave 0.4 s (ease in). About one pair every few minutes, only when the voice names a file.
- **Speech.** The source talks almost without stopping: speech covers about 86% of the runtime and only nine pauses in nine minutes run past 0.6 s, so gaps and retakes were cut out of the voice. Pace about 170 words a minute (estimated by ear, not measured from a transcript). Bill at his normal speed lands close to that.

## Sound

- **Voice:** ElevenLabs voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed, never slowed. Tell me which voice you are using when you show the script. Direct it as a friendly, practical teacher. One take per section, with word timings; trim every pause over 0.6 s.
- **Music:** `sounds/music.ogg` ("Balance", light and steady), only under the cold open (from 0 s, fading out over 2 s by the end of the preview) and back under the close (fading in over 1.5 s with the follow strip), about 20 LU under the voice. The whole body of the video has no music, as in the source, where the floor drops to silence between words.
- **Sound effects:** few and quiet; the voice does the work.

| File | Where it lands | Level (effect peak against the voice peak) | Prompt for a custom ElevenLabs version |
|---|---|---|---|
| `click.ogg` | Only the clicks the voice points at ("hit send", "open settings"): the press frame, 3 to 8 per minute at most | about 24 dB under | "soft real mouse click, close, dry" |
| `swish.ogg` | A fly-in arriving and leaving: its peak on the frame the window settles, and again as it leaves | about 22 dB under | "very short soft paper swish, under half a second" |
| `open.ogg` | The wordmark landing, the first preview clip | about 20 dB under | "gentle soft UI open sound, warm" |

- **Mix:** voice normalised to -16 LUFS; effects and music as above; then the full mix to -14 LUFS integrated with a true peak of -1.5 dB. `kit/mix.py` does all of this from a voice file and a list of cue times.

The sources and licences are in `sounds/README.md`. All are public domain (CC0) and none is shared with another style.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as one person teaching a friend, at about 165 to 175 words a minute (a 9 minute video is about 1,500 words): short spoken sentences, "you" and "I", one instruction per sentence, said as the cursor does it. Order: a face open that says what the viewer will have by the end (and the product name, for the wordmark), the preview beat ("by the end, you'll have this, this and this"), then one section per task in the order a new user would do them, each ending on a real result, then a face close with the follow line. Mark every line FACE or SCREEN, keeping the FACE share I picked, mark which recording and seconds go with each SCREEN line, and mark FILE where the voice names a file (a fly-in). Show it as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Save `storyboard.md`: for each shot, FACE (line, length) or SCREEN (recording, start and end seconds, speed-ups, the clicks the voice points at) or FLY-IN (which file screenshot, on which word). List the five to seven preview clips (recording and seconds). Check every SCREEN shot has its recording and every FLY-IN its screenshot; list anything missing and wait.
3. **Cost.** HeyGen for the face seconds (from the shot list) plus the ElevenLabs voice characters. Tell me the total.
4. **Stills.** With `kit/screencast.py`, make one still per shot at the video's size: a frame of the recording with `cursor_spot()` at the click, `flyin()` at its settled point, `montage()` for each preview clip, `wordmark()` over a dark studio frame, `lower_third()` for the close. For face shots, use a frame from a HeyGen test or `studio_plate()` as a stand-in and say so.
5. **Compare.** Check each still against `reference/frames/` and `examples/keyframes/`: screens raw and full bleed with nothing drawn on them but the spot, the fly-in shadow soft and large, the mat flat grey, the studio dark and warm. Remove anything that looks like a callout, caption or card.
6. **Sheet.** Lay the stills out as one numbered sheet with each shot's line and length, the face seconds and the cost. Show it and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

7. **Voice.** Generate Bill section by section with word timings; trim pauses over 0.6 s; join into one track.
8. **Face.** Render the FACE lines in HeyGen from the same audio, on a dark, warm studio background, 1080p, as one render if you can, then cut it into spots. Cut out of the face where the speech ends on the audio.
9. **Screens.** Cut each recording to its lines; speed up typing and waiting (2 to 4 times, `setpts` in ffmpeg); keep results at real speed. Read the recording frame by frame and draw `cursor_spot()` on each frame from the cursor positions (log them while recording, or find the cursor with template matching), with the press pulse on the click frames. Never scale or move the recording.
10. **Additions.** Draw the preview clips with `montage()`, the wordmark, the fly-ins with `flyin()` (each on its word), and the follow strip, at 30 fps.
11. **Sound.** Write the cue times (clicks the voice points at, fly-ins, wordmark) to `cues.json` and run `python3 kit/mix.py voice.wav cues.json mix.wav`.
12. **Check and deliver.** Run the checks below, then one MP4 at the size I chose, 30 fps, H.264, AAC. Tell me what it cost and anything that differs from the storyboard.

## Do's and don'ts

- Do let the real screen carry the video: full bleed, square on, the app's own colours, for 40 seconds or more at a time.
- Do keep the cursor spot on for every screen shot, under the cursor, with a pulse only on clicks.
- Do cut every pause and every dead second of loading or typing; the voice should almost never stop.
- Do fly in a file only when the voice names it, and hold it perfectly still once it settles.
- Do put the first face spot in the first 10 seconds and the wordmark in it, then show the finished results in the preview before teaching anything.
- Do keep face spots full frame and on their own, in a dark, warm studio, at the share I picked.
- Don't add callout boxes, arrows, captions, pills, chapter cards or a face bubble: that is Callout Walkthrough or Corner Sweep, not this style.
- Don't zoom or pan the screen recording, and don't record in dark mode.
- Don't put music under the teaching part, or a sound on every click.
- Don't use another brand's logo or name in the wordmark, or the source creator's name, face, set or handle anywhere.

## Checks

Before you call the video done:

- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`). Here: every screen frame is the recording at 1:1, and a settled fly-in does not move by a pixel.
- Three frames from your video (a face spot, a screen with the cursor spot, a fly-in) look like the same series as `reference/frames/`, without the source's brand, words, face or set.
- No frame has a callout, caption, pill, chapter card or face bubble; the only additions are the spot, fly-ins, the preview mat, the wordmark and the follow strip.
- Every click the voice points at is visible on screen with the spot pulsing on the press frame; the spot never drifts off the cursor.
- The face share matches what I picked (add up the face seconds), the first face spot starts in the first 10 seconds, and no face shot runs on after its line ends.
- Every fly-in lands on the word that names its file and its shadow is soft, with no hard edge.
- Every on-screen word I added (wordmark, handle, mat strip) is spelled right.
- Screen text is readable on a phone at the video's size: if not, re-record at a higher browser zoom.
- The voice is clear for the whole video, music only plays under the open and the close, and no pause runs longer than about 0.6 s.
- The final file plays from start to end with sound, at -14 LUFS (within 1 LU) and a true peak of -1.5 dB or lower.
