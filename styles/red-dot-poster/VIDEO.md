# Red Dot Poster video style

A fast, vertical editorial reel where every shot is a designed poster. A black and white cut-out subject stands in front of one big red circle or red block, on a soft grey poster or a pure black page, with tiny print-style labels, thin guide lines, a huge blurred word behind it and two lines of words on top. It suits punchy one-idea shorts for Shorts, Reels and TikTok: a claim, a reframe, a short list, a call to act.

## At a glance

| | |
|---|---|
| **Good for** | Punchy vertical shorts with one idea: a claim, a reframe, a quick list. Promos for physical products or personal brands with real photos. |
| **Not good for** | Product demos (cuts are too fast to show steps) and testimonials. Long or calm videos. |
| **Best audience** | Social viewers who scroll fast: creators, personal brands, fashion, culture and opinion content. People who like bold editorial poster design. |
| **Pros** | Very eye-catching in a feed: one red shape, bold posters, fast cuts. Can use your own photos instead of an image tool. |
| **Cons** | The fastest style here; the script must be tight and the voice clear. Lots of small design details to get right. Greyscale and red may not suit every brand. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/red-dot-poster
```

Then open and look at every image in `styles/red-dot-poster/examples/keyframes/` and pull a few frames from `styles/red-dot-poster/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/red-dot-poster/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Images | **OpenArt** (or a similar image generator), with two or three frames from `examples/keyframes/` attached as a style reference | My own photos, product shots or screenshots, cut out and made black and white in code. Every shot then uses one of them as its subject |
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

**General vibe (no screenshots):** social short, explainer (including tutorials) and thought leadership need no product shots: the subjects are generated cut-outs. A promo always needs my real product photos or screenshots.

**Does not make:** product demo (the 1.5 second cuts are too fast to walk through steps on a screen) or testimonial (the style never shows a real person's face unless it is me, and it has no room for quotes and figures). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style (rebuilt with our own words, a made-up studio and OpenArt subjects; every word, shape and move drawn in code by `kit/`). Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|------|------------|---------------|
| `examples/preview.mp4` | Our own example (13.4 s, 9:16, silent) | Watch it first. Pull a frame every 0.05 seconds across the three moving transitions (about 2.7 to 3.05 s, 4.15 to 4.5 s and 6.9 to 7.25 s) to see the scroll-up, the zoom through the words and the side slide |
| `examples/keyframes/` | Six frames from it, one per poster layout | Check every still and shot against them |
| `kit/` | The code that drew the example | A starting point for the frames in code |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video. The timings in "Motion and pacing" below are the pacing model.

Copy the look, not the content: the example's words, labels and studio name are made up. Never show a real or famous person, a film or cartoon character, or another company's logo.

## Look

- **Frame.** The size I chose in stage 1. Type sizes below are for a short side of 1080 px; scale them with the short side.
  - **9:16, 1080x1920 (the native shape).** Words in the upper third (the top of the stack about 28 to 35 percent down). The subject fills the lower 55 to 60 percent, centred or pushed to one side so it is cropped by the bottom or side edge. The red shape sits behind the subject's head and shoulders, about 50 to 60 percent down. The huge blurred word runs across the bottom fifth.
  - **16:9, 1920x1080.** The subject and its red shape take the right half, cropped by the bottom edge. The word stack sits in the left third, vertically centred. The huge blurred word runs across the bottom third, behind both. Labels stay in the corners.
  - **4:5, 1080x1350.** The 9:16 layout, with the word stack in the top quarter and the subject about 10 percent smaller so the red shape still fits whole.
- **Two stages, alternated.** Most shots are a **grey poster**: a soft radial gradient from `#EAE8E9` in the middle to a warm grey `#817778` in the corners, like a studio backdrop. Every third or fourth shot flips to a **black page**, `#000000`, for a change of beat. Never more than three grey shots in a row.
- **One subject per shot.** A black and white photographic cut-out, sharp, high contrast, with a soft shadow behind it. Subjects are big and close: a head and shoulders, a figure from the knees up, an object filling half the frame. Some carry a surreal twist (a person with a boulder for a head, a single figure on a tall black plinth, a planet rising from the bottom edge).
- **The red.** One flat red shape per grey shot, `#C40010`: a big circle behind the subject (most shots), or a tall rectangle with a thin red outline frame offset around it. Small red dots (one or two, 20 to 60 px) and a dotted red arc can repeat it elsewhere in the frame. Black pages have no red shape, or only one small red dot. If I said yes to a site's brand, its main colour replaces the red everywhere.
- **Everything else greyscale.** No other colour in the subjects or the stage. Once per video, a small inset in the top-left corner, a black box holding a colour photo of the same object as the main subject, may keep its colour as a deliberate accent.
- **Poster furniture.** Tiny print-style labels, set in code: a two-line title in the top-left, a small issue number in a circle top-right, a short row of uppercase words along a thin horizontal rule, a tiny barcode or QR-style block near the subject, "Next" with a small arrow, three dots, thin vertical guide lines down the sides, and large thin circular guide lines (1 px, black or white at 30 to 50 percent) that loop off the edges. Use three to five pieces per shot, never on top of the subject's face. They are decoration: write your own short labels (the brand name, the episode, the date, a section name), never another brand's.
- **Huge blurred word.** One giant word from the line (the key word of the shot), set about 3 to 5 times the frame width in Inter Tight Black, blurred 8 to 14 px, cropped by the bottom or side edge. Black at about 90 percent on grey posters; mid grey `#5A5A5A` on black pages, sometimes in two staggered lines. It sits behind the subject and slides slowly sideways.
- **People.** Generated people only, or people from my own photos. Never a real or famous person, and never a film, TV or cartoon character.
- **Wordmark.** The brand name small at the top of the end card; on other shots it may sit in the top-left title label.
- **End card.** A black page, the brand name or logo centred in white (Inter Tight SemiBold, about 56 px), held for about 2 seconds.
- **Words are never drawn by the image model.** Every word on screen is set in code. Image prompts must ask for no text.

### On-screen type (set in code)

- **Font:** Inter Tight. Free to download. Labels in Inter (Medium, uppercase, 12 to 16 px, letter spacing +6 percent).
- **Two-line stack:** a small lead line (Inter Tight Regular, about 44 px) sits directly on top of a big key phrase (Inter Tight SemiBold, about 110 to 130 px), both with tight letter spacing (about -5 percent) and almost no gap between them. The lead line often starts a little to the right of the big line, as in "it's about how / **you absorb**". The big line is the key word or two of the spoken line.
- **Colour:** white `#FFFFFF` on black pages and wherever the words cross the subject or the red shape, with a soft dark shadow (blur about 20 px, 40 percent) so they read. Ink `#111111` or dark grey `#2A2A2A` on plain grey poster.
- **Dim, then lit.** The whole stack for a line is often set up before it is spoken, with the words not yet said at about 40 percent opacity (light grey), and each word turns full white or full ink on the frame the voice says it ("getting **good**", "the **skills**", "in **movies**", "**films**"). Use this on at least half the lines.
- **Lone words.** A short joining word can arrive alone first, small and centred, before its line ("it's", "the", "and", "in"), and the rest of the stack builds around it.
- **One quiet shot.** Once per video, a single small line (Inter Tight Regular, about 34 px, ink) beside a small lone subject, with no big line, as a breath between busy shots.
- **Few words at once.** Two to five words on screen. Never a paragraph.
- **Position:** it moves from shot to shot: inside the red circle over the subject's head, centred at about 45 percent down, high at about 12 to 20 percent above a portrait, or a little right of centre. The words may overlap the top of the subject. Never the same position three shots running.
- **Brand:** if I said yes to a site's brand and its headline font is free, it replaces Inter Tight SemiBold for the big line only.

## Motion and pacing

- **Very fast.** A new shot every 0.7 to 1.7 seconds; aim for an average of about 1.4 seconds, with one quick 0.7 second shot and the last subject before the end card held for about 2.5. The words change with the voice, about every 0.5 to 0.8 seconds.
- **Voice pace.** About 160 to 175 words a minute in this style. Write the script for about 160 words a minute and keep the voice at normal speed.
- **Word reveals:** a stack arrives out of a blur (about 12 px to 0) with a fade and a small rise of about 10 px, in 0.2 seconds, the lead line 0.1 to 0.2 seconds before the big line, then its words light up one by one as "On-screen type" describes. Old words leave by blurring out in 0.15 seconds as the next words land. When a line follows another on the same shot, the old stack slides up and out of the top of the frame as the new one comes in below it, like a feed scrolling.
- **Inside every shot something moves.** Pick one per shot: the whole poster drifts up slowly (about 3 percent of the frame height per second); the camera tilts so the subject passes out of the bottom (a planet rising and leaving); the camera pans so the subject slides to one side and the words re-centre; the subject slides in from a side edge in the first 0.2 seconds while the red shape is already there. The red circle can rise and grow behind the subject in the first half second. The huge background word slides sideways all shot (two staggered lines both moving left on black pages) and sharpens as the shot goes on. Small furniture pops on with a click (a white square, an arrow, a red dot, a red cross mark). Nothing is ever frozen.
- **Transitions.** About six in ten are hard cuts on the beat, with nothing before them. The rest use one of three moving transitions, each at most once or twice per video, always right before a cut:
  - **Scroll up:** the whole poster slides up faster and faster over the last 0.35 seconds (about a third of the frame height), the huge word rising and sharpening with motion blur, then a hard cut. Use it to leave a grey poster for a black page.
  - **Zoom through the words:** the word stack scales up hard over the last 0.3 seconds until it fills and overflows the frame (about 4 times its size), then a hard cut. Use it to leave a black page for a grey poster.
  - **Side slide:** the whole poster slides sideways, speeding up over the last 0.4 seconds (about a quarter of the frame width), then a hard cut to a poster laid out the other way round.
  No dissolves, no wipes, no slow zooms on a still.
- **Stage flips.** A cut from a grey poster to a black page (or back) lands on a strong beat and carries the shutter sound.
- **Close:** hard cut to the black end card. The brand name starts a little large and settles smaller (from about 110 to 100 percent) over its 2 seconds, then the picture cuts to black.

## Sound

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear, confident, conversational library voice and tell me which. Direct it as a quick, sure voice giving one friend a piece of advice. Get word-level timings with it.
- **Music:** one laid-back lo-fi hip hop beat with no vocals, steady drums, about 100 to 110 bpm. Use `sounds/music.ogg` unless I ask for a new one. Keep it about 15 LU under the voice, ducked a little when the voice speaks, with a short fade in. Cut shots on its beats where you can. Two or three times per video, before a moving transition or a stage flip, drop the music out for about a quarter of a second and bring it back on a hit (the thump), with the cut 0.2 to 0.3 seconds after the hit. The music stops dead on the cut to the end card, which is silent.
- **Sound effects:** use the set in `sounds/` (`swish.ogg`, `click.ogg`, `thump.ogg`, `shutter.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|-----------|--------|
  | Swish | Each new word line as it blurs in (about one every 0.5 to 1 second), and under each scroll-up, zoom-through or side slide | "A very short soft swish of air, a quick hand movement, no tone, under a quarter of a second" |
  | Click | Small poster furniture popping on: a white square, an arrow, a red dot, a label | "A tiny clean interface click, dry and very short" |
  | Thump | Each hard cut to a new grey poster, and the hit after a music drop-out | "A short low muffled thump, like a fist on a padded table, no ring, a third of a second" |
  | Shutter | A cut that flips between the grey poster and the black page | "A single camera shutter click, crisp, mechanical, under one second" |

  Put each effect's loudest point exactly on the frame where the word or cut lands. Skip a swish when two lines land less than 0.4 seconds apart.
- **Mix:** voice normalised to about -15 LUFS. Swish about 16 dB under the voice, click about 16 dB under, thump about 8 dB under, shutter about 10 dB under. Then the full mix to -15 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken script for the target length, at about 160 words a minute, as short lines of 3 to 7 words that each finish a thought. Open on a reframe the viewer recognises ("It's not about X, it's about Y"). Keep every fact in the source. Mark the key words of each line in bold: those become the big line on screen, and the rest of the line becomes the small lead line. Show me the script as plain text and wait for my yes before step 2.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the script into shots of 0.7 to 1.7 seconds (one or two script lines each). For each one write: the voice lines, the stage (grey poster or black page), the subject and any twist, the red shape (circle or block, and where), the word stacks in order, the huge background word, the one movement inside the shot, how the shot ends (hard cut, scroll up, zoom through the words or side slide), three to five pieces of poster furniture with their label words, which of my assets it uses, and which sound lands where. Plan the grey and black alternation for the whole video. For a promo, use my product shots as the subjects of about half the shots, and check that every such shot has one (see "Video type and assets"). Save it as `storyboard.md`.
3. **Cost check.** Say which tools you will use and which free fallbacks. With an image tool, each shot needs one image (a 30 second video is about 20 to 22 shots). Look up the current credit cost, tell me the total, and offer the free route (my own photos, cut out in code) if it is high.
4. **Stills.** Generate one subject image per shot, in a tall shape for 9:16 (1080x1920), a wide shape for 16:9 (1920x1080) or 4:5 (1080x1350), as stage 1 decided. Attach two or three frames from `examples/keyframes/` to every generation as a style reference for the photo look only. Use this prompt, changing only the subject line:

   > Black and white photograph, high contrast, deep blacks, sharp detail, [9:16, 16:9 or 4:5]. [THE SUBJECT AND ANY TWIST], shot large and close, isolated on a plain flat light grey background so it can be cut out. Editorial poster photography, studio light, soft shadow. No colour, no text, no letters, no logos, not a real or famous person, not a film or cartoon character.

   With no image tool, take my photos or product shots instead, cut them out and turn them black and white in code (keep the one colour inset only if I want it). Check every still against "Look". Regenerate any that has colour, a busy background, text, a real or famous face, or a painted or 3D-cartoon look.
5. **Sheet.** Build one finished frame per shot in code (stage, red shape, subject, furniture, huge word, word stack) at the video's size, put them on one sheet, numbered, with the voice line under each, beside three frames from `examples/keyframes/` for comparison. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings. If I recorded it myself or used another tool, get the word timings with Whisper. Work out from the timings when each shot starts and each word lands, and nudge cuts onto the nearest music beat if it is within 0.1 seconds.
7. **Cut-outs.** Cut each subject off its background with rembg (keep the alpha channel), make it greyscale, and lift the contrast so blacks are deep.
8. **Frames.** Write a script that builds every frame at 30 fps: the stage gradient or black page, the guide circles and lines, the huge blurred word, the red shape, the subject with its shadow, the furniture, the word stacks timed to the word timings, the one movement inside each shot, the dim-then-lit word timing, the three moving transitions where the storyboard puts them, and the end card. Draw the subject and the red shape on separate layers so they can move a little differently (subject slightly faster, for depth).
9. **Check frames.** Before the full render, render single frames at the busiest moments and at the peak of one moving transition, and check them against "On-screen type" (and `examples/keyframes/`). Fix any text that is cut off, unreadable over the subject, or a different size, weight or position from what this file says.
10. **Sound.** Place the effects from `sounds/` on the word and cut times, add the music, and mix. `sounds/README.md` gives the level for each sound.
11. **Deliver.** One MP4 at the size I chose in stage 1 (1080x1920, 1920x1080 or 1080x1350), 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do make every shot look like a designed poster: stage, red shape, subject, huge word, small labels, word stack.
- Do cut fast, on the beat: mostly hard cuts, with a scroll-up, a zoom through the words or a side slide now and then.
- Do alternate grey posters and black pages, and flip with the shutter sound.
- Do keep everything greyscale except the red (or my brand colour).
- Do set every word in code, and write your own label words.
- Don't copy the reference content: its people, characters, brand, words or labels. Copy the look.
- Don't show a real or famous person, a film or cartoon character, or a real logo.
- Don't put more than one red shape per shot, or more than five words on screen at once.
- Don't hold a shot longer than about 1.7 seconds (2.5 for the last one), and don't let anything sit frozen.
- Don't use dissolves, wipes or slow zooms as transitions.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/red-dot-poster/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and "On-screen type" (and look like the same series as `examples/keyframes/`).
- Every on-screen word is spelled right and lands on the same frame as the voice says it.
- The only colour in the video is the red (or my brand colour), plus at most one colour inset.
- Something moves in every shot, at least half the lines use the dim-then-lit words, and no moving transition is used more than twice.
- Grey posters and black pages alternate; no more than three grey shots in a row.
- No text is cut off at the video's size, and all of it reads on a phone.
- The voice is clear over the music and the effects for the whole video.
- No real or famous person, no known character and no real logo appears.
- The final file plays from start to end with sound.
