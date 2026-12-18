# Red Dot Poster video style

A fast, vertical editorial reel where every shot is a designed poster. A black and white cut-out subject stands in front of one big red circle or red block, on a soft grey poster or a pure black page, with tiny print-style labels, thin guide lines, a huge blurred word behind it and two lines of words on top. It suits punchy one-idea shorts for Shorts, Reels and TikTok: a claim, a reframe, a short list, a call to act.

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/red-dot-poster
```

Then open and look at every image in `styles/red-dot-poster/reference/` and pull a few frames from `styles/red-dot-poster/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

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
| Images | **OpenArt** (or a similar image generator), with two or three frames from `reference/inspiration/` attached as a style reference | My own photos, product shots or screenshots, cut out and made black and white in code. Every shot then uses one of them as its subject |
| Sound effects | The set in `sounds/`: swish, click, thump, shutter. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Python with Pillow and NumPy, rembg, the Inter Tight font | Free |

Only Claude and the free tools are required. The other paid tools make it look and sound better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** social short, explainer, thought leadership, promo.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Social short | None. Subjects are generated, or cut from my own photos | Logo for the end card (PNG or SVG, transparent background); brand accent colour to replace the red |
| Explainer | None | Logo; brand colour |
| Thought leadership | None | Logo; a few photos of me (at least 1080 px on the short side), which become the black and white cut-out subjects; the link to the post the video is drawn from |
| Promo | Product photos or product screenshots: at least one per shot that shows the product (about half the shots), PNG or JPG, at least 1080 px on the short side, product on a plain background if it is a photo. Logo (PNG or SVG) | Brand colour; photos of the team |

**Does not make:** product demo (the 1.5 second cuts are too fast to walk through steps on a screen) or testimonial (the style never shows a real person's face unless it is me, and it has no room for quotes and figures). Suggest a style from `styles/index.md` that does.

## Reference images

This style was drawn from an inspiration video, which is kept here so you can see the look, type, motion and pace for yourself. `reference/stills/`, `reference/frames/` and `reference/avoid/` come with the first real video made with this prompt.

| Folder | What is in it | How to use it |
|--------|---------------|---------------|
| `examples/preview.mp4` | The inspiration video this style was drawn from (15 seconds, 9:16, with its own voice, music and sounds) | Watch it first. Pull a frame every 0.1 seconds across one transition (about 2.5 to 3.1 s) and one word change (about 9.0 to 9.6 s) to see the push-in and the word reveals |
| `reference/inspiration/` | Ten frames from the inspiration video | The target for every frame you build: the grey poster and the black page, the red shape behind the subject, the two-line word stack, the tiny labels, the huge blurred word |

Copy the look, not the content. The inspiration video belongs to another brand and shows real actors and film characters: never use its logo, brand name, words, footage, music, sounds, people or characters in my video, and never use the reference frames themselves as images.

## Look

- **Frame.** The size I chose in stage 1. Type sizes below are for a short side of 1080 px; scale them with the short side.
  - **9:16, 1080x1920 (the native shape).** Words in the upper third (the top of the stack about 28 to 35 percent down). The subject fills the lower 55 to 60 percent, centred or pushed to one side so it is cropped by the bottom or side edge. The red shape sits behind the subject's head and shoulders, about 50 to 60 percent down. The huge blurred word runs across the bottom fifth.
  - **16:9, 1920x1080.** The subject and its red shape take the right half, cropped by the bottom edge. The word stack sits in the left third, vertically centred. The huge blurred word runs across the bottom third, behind both. Labels stay in the corners.
  - **4:5, 1080x1350.** The 9:16 layout, with the word stack in the top quarter and the subject about 10 percent smaller so the red shape still fits whole.
- **Two stages, alternated.** Most shots are a **grey poster**: a soft radial gradient from `#EAE8E9` in the middle to a warm grey `#817778` in the corners, like a studio backdrop. Every third or fourth shot flips to a **black page**, `#000000`, for a change of beat. Never more than three grey shots in a row.
- **One subject per shot.** A black and white photographic cut-out, sharp, high contrast, with a soft shadow behind it. Subjects are big and close: a head and shoulders, a figure from the knees up, an object filling half the frame. Some carry a surreal twist (a person with a boulder for a head, a single figure on a tall black plinth, a planet rising from the bottom edge).
- **The red.** One flat red shape per grey shot, `#C40010`: a big circle behind the subject (most shots), or a tall rectangle with a thin red outline frame offset around it. Small red dots (one or two, 20 to 60 px) and a dotted red arc can repeat it elsewhere in the frame. Black pages have no red shape, or only one small red dot. If I said yes to a site's brand, its main colour replaces the red everywhere.
- **Everything else greyscale.** No other colour in the subjects or the stage. A small inset photo in one corner may keep its own colour once per video, as a deliberate accent.
- **Poster furniture.** Tiny print-style labels, set in code: a two-line title in the top-left, a small issue number in a circle top-right, a short row of uppercase words along a thin horizontal rule, a tiny barcode or QR-style block near the subject, "Next" with a small arrow, three dots, thin vertical guide lines down the sides, and large thin circular guide lines (1 px, black or white at 30 to 50 percent) that loop off the edges. Use three to five pieces per shot, never on top of the subject's face. They are decoration: write your own short labels (the brand name, the episode, the date, a section name), never another brand's.
- **Huge blurred word.** One giant word from the line (the key word of the shot), set about 3 to 5 times the frame width in Inter Tight Black, blurred 8 to 14 px, cropped by the bottom or side edge. Black at about 90 percent on grey posters; mid grey `#5A5A5A` on black pages, sometimes in two staggered lines. It sits behind the subject and slides slowly sideways.
- **People.** Generated people only, or people from my own photos. Never a real or famous person, and never a film, TV or cartoon character.
- **Wordmark.** The brand name small at the top of the end card; on other shots it may sit in the top-left title label.
- **End card.** A black page, the brand name or logo centred in white (Inter Tight SemiBold, about 56 px), held for about 2 seconds.
- **Words are never drawn by the image model.** Every word on screen is set in code. Image prompts must ask for no text.

### On-screen type (set in code)

- **Font:** Inter Tight. Free to download. Labels in Inter (Medium, uppercase, 12 to 16 px, letter spacing +6 percent).
- **Two-line stack:** a small lead line (Inter Tight Regular, about 44 px) sits directly on top of a big key phrase (Inter Tight SemiBold, about 110 to 130 px), both with tight letter spacing (about -5 percent) and almost no gap between them. The lead line often starts a little to the right of the big line, as in "it's about how / **you absorb**". The big line is the key word or two of the spoken line.
- **Colour:** white `#FFFFFF` on black pages and wherever the words cross the subject or the red shape, with a soft dark shadow (blur about 20 px, 40 percent) so they read. Ink `#111111` or dark grey `#3A3A3A` on plain grey poster.
- **Few words at once.** Two to five words on screen. Never a paragraph.
- **Position:** centred, in the upper third, over or just above the subject's head. The words may overlap the top of the subject.
- **Brand:** if I said yes to a site's brand and its headline font is free, it replaces Inter Tight SemiBold for the big line only.

## Motion and pacing

- **Very fast.** A new poster every 1.2 to 1.8 seconds (the inspiration averages about 1.5 seconds; the last subject before the end card may hold 2.5). The words change with the voice, about every 0.5 to 0.8 seconds.
- **Voice pace.** About 160 to 175 words a minute in the inspiration. Write the script for about 160 words a minute and keep the voice at normal speed.
- **Word reveals:** the lead line arrives first, then the big line under it 0.1 to 0.2 seconds later. Each arrives out of a blur (about 12 px to 0) with a fade and a small rise of about 10 px, in 0.2 seconds. Single words may arrive word by word with the voice ("and" first, then "implementing", then "it"). The stack keeps drifting slowly upward (about 2 percent of the frame height per second). Old words leave by blurring out in 0.15 seconds as the next words land.
- **The push into each cut.** Every shot moves all the time: the whole poster (subject, red shape, labels) pushes in slowly, about 4 to 6 percent over the shot. In the last 0.3 to 0.4 seconds of the shot the push speeds up hard (to about 115 to 120 percent, with the poster rising) and the huge background word grows and sharpens, then a hard cut to the next poster on the beat. This accelerating push is the style's signature transition. No dissolves, no wipes.
- **Inside a shot:** the red shape scales in from about 80 percent in the first 0.3 seconds, eased out. Small furniture pops on with a click (a white square, an arrow, a red dot). The huge word slides sideways slowly. Nothing is ever frozen.
- **Stage flips.** A cut from a grey poster to a black page (or back) lands on a strong beat and carries the shutter sound.
- **Close:** hard cut to the black end card, the brand name blurs in, holds about 2 seconds, then the picture cuts to black with the music.

## Sound

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear, confident, conversational library voice and tell me which. Direct it as a quick, sure voice giving one friend a piece of advice. Get word-level timings with it.
- **Music:** one laid-back lo-fi hip hop beat with no vocals, steady drums, about 100 to 110 bpm. Use `sounds/music.ogg` unless I ask for a new one. Keep it about 15 LU under the voice, ducked a little when the voice speaks, with a short fade in and a quick fade out on the end card. Cut shots on its beats where you can.
- **Sound effects:** use the set in `sounds/` (`swish.ogg`, `click.ogg`, `thump.ogg`, `shutter.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|-----------|--------|
  | Swish | Each new word line as it blurs in, about one every 0.5 to 1 second | "A very short soft swish of air, a quick hand movement, no tone, under a quarter of a second" |
  | Click | Small poster furniture popping on: a white square, an arrow, a red dot, a label | "A tiny clean interface click, dry and very short" |
  | Thump | Each hard cut to a new grey poster, at the end of the fast push | "A short low muffled thump, like a fist on a padded table, no ring, a third of a second" |
  | Shutter | A cut that flips between the grey poster and the black page | "A single camera shutter click, crisp, mechanical, under one second" |

  Put each effect's loudest point exactly on the frame where the word or cut lands. Skip a swish when two lines land less than 0.4 seconds apart.
- **Mix:** voice normalised to about -15 LUFS. Swish about 16 dB under the voice, click about 16 dB under, thump about 8 dB under, shutter about 10 dB under. Then the full mix to -15 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken script for the target length, at about 160 words a minute, as short lines of 3 to 7 words that each finish a thought. Open on a reframe the viewer recognises ("It's not about X, it's about Y"). Keep every fact in the source. Mark the key words of each line in bold: those become the big line on screen, and the rest of the line becomes the small lead line. Show me the script as plain text and wait for my yes before step 2.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the script into shots of 1.2 to 1.8 seconds (about two script lines each). For each one write: the voice lines, the stage (grey poster or black page), the subject and any twist, the red shape (circle or block, and where), the word stacks in order, the huge background word, three to five pieces of poster furniture with their label words, which of my assets it uses, and which sound lands where. Plan the grey and black alternation for the whole video. For a promo, use my product shots as the subjects of about half the shots, and check that every such shot has one (see "Video type and assets"). Save it as `storyboard.md`.
3. **Cost check.** Say which tools you will use and which free fallbacks. With an image tool, each shot needs one image (a 30 second video is about 18 to 20 shots). Look up the current credit cost, tell me the total, and offer the free route (my own photos, cut out in code) if it is high.
4. **Stills.** Generate one subject image per shot, in a tall shape for 9:16 (1080x1920), a wide shape for 16:9 (1920x1080) or 4:5 (1080x1350), as stage 1 decided. Attach two or three frames from `reference/inspiration/` to every generation as a style reference for the photo look only. Use this prompt, changing only the subject line:

   > Black and white photograph, high contrast, deep blacks, sharp detail, [9:16, 16:9 or 4:5]. [THE SUBJECT AND ANY TWIST], shot large and close, isolated on a plain flat light grey background so it can be cut out. Editorial poster photography, studio light, soft shadow. No colour, no text, no letters, no logos, not a real or famous person, not a film or cartoon character.

   With no image tool, take my photos or product shots instead, cut them out and turn them black and white in code (keep the one colour inset only if I want it). Check every still against "Look". Regenerate any that has colour, a busy background, text, a real or famous face, or a painted or 3D-cartoon look.
5. **Sheet.** Build one finished frame per shot in code (stage, red shape, subject, furniture, huge word, word stack) at the video's size, put them on one sheet, numbered, with the voice line under each, beside three frames from `reference/inspiration/` for comparison. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings. If I recorded it myself or used another tool, get the word timings with Whisper. Work out from the timings when each shot starts and each word lands, and nudge cuts onto the nearest music beat if it is within 0.1 seconds.
7. **Cut-outs.** Cut each subject off its background with rembg (keep the alpha channel), make it greyscale, and lift the contrast so blacks are deep.
8. **Frames.** Write a script that builds every frame at 30 fps: the stage gradient or black page, the guide circles and lines, the huge blurred word, the red shape, the subject with its shadow, the furniture, the word stacks timed to the word timings, the slow push and the fast push into each cut, and the end card. Draw the subject and the red shape on separate layers so the push can scale them a little differently (subject slightly faster, for depth).
9. **Check frames.** Before the full render, render single frames at the busiest moments and at the peak of one fast push, and check them against "On-screen type" (and `reference/inspiration/`). Fix any text that is cut off, unreadable over the subject, or a different size, weight or position from what this file says.
10. **Sound.** Place the effects from `sounds/` on the word and cut times, add the music, and mix. `sounds/README.md` gives the level for each sound.
11. **Deliver.** One MP4 at the size I chose in stage 1 (1080x1920, 1920x1080 or 1080x1350), 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do make every shot look like a designed poster: stage, red shape, subject, huge word, small labels, word stack.
- Do cut fast, on the beat, with the accelerating push into every cut.
- Do alternate grey posters and black pages, and flip with the shutter sound.
- Do keep everything greyscale except the red (or my brand colour).
- Do set every word in code, and write your own label words.
- Don't copy the reference content: its people, characters, brand, words or labels. Copy the look.
- Don't show a real or famous person, a film or cartoon character, or a real logo.
- Don't put more than one red shape per shot, or more than five words on screen at once.
- Don't hold a shot longer than about 2 seconds (2.5 for the last one), and don't let anything sit frozen.
- Don't use dissolves, wipes or slow zooms as transitions.

## Checks

Before you call the video done:

- Three frames from your video match every point in "Look" and "On-screen type" (and look like the same series as `reference/inspiration/`, without its brand or people).
- Every on-screen word is spelled right and lands on the same frame as the voice says it.
- The only colour in the video is the red (or my brand colour), plus at most one colour inset.
- Every shot pushes in, and every cut has the fast push before it.
- Grey posters and black pages alternate; no more than three grey shots in a row.
- No text is cut off at the video's size, and all of it reads on a phone.
- The voice is clear over the music and the effects for the whole video.
- No real or famous person, no known character and no real logo appears.
- The final file plays from start to end with sound.
