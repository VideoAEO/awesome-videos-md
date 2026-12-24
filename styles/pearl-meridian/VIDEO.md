# Pearl Meridian video style

A bright, fast launch film for an assistant that works while you sleep. Pale grey chat, then a hard cut to a pearly gradient split by one sharp line, with small white dots riding on glowing shapes. The finished work appears as magazine-like report cards in sage, cream, lilac and coral. Near the end one landscape is cut into vertical strips, each showing a different hour of the same night.

## At a glance

| | |
|---|---|
| **Good for** | Launches of AI assistants and agents that do real work and hand back something finished, 30 to 60 seconds. |
| **Not good for** | Slow tutorials, serious security products, talking-head videos. |
| **Best audience** | Founders, small teams and early users, on a launch page, X, LinkedIn or YouTube. |
| **Pros** | Feels rich and alive with free tools: no image or video model. Many different pictures keep people watching. |
| **Cons** | Needs 15 to 20 small pictures, cards and screens for 30 seconds. Too few and it feels empty. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/pearl-meridian
```

Then open and look at every image in `styles/pearl-meridian/reference/` and pull a few frames from `styles/pearl-meridian/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/pearl-meridian/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| The agent | **Claude** (Claude Code; the example was made on **Claude Opus 5.6**) | Required |
| Gradients, dots, cards, chat and type | **HTML, CSS and WebGL** in headless Chrome, driven by Playwright, starting from `kit/moves/` | Required, free |
| The landscape at 13 moments of a night, and the photos | **Blender** through its Python module (`pip install bpy`), starting from `kit/blender/` | Your own photos for the cards. The night landscape needs Blender, or a timelapse you filmed with a still camera |
| Your product screens | Screenshots you send, redrawn as clean cards | Made-up cards in the same style (general vibe only) |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have |
| Assembly | ffmpeg, the fonts Host Grotesk, Instrument Serif and Spline Sans Mono | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, product demo, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), two or three requests a user would type, the results your product hands back, and 3 to 6 product screenshots (1600 px wide or more) | 4 to 8 photos from your customers' world, one accent colour |
| Product demo | The same, plus one real task from request to result | Real figures for the cards |
| Social short | One request, one result, a logo | 2 to 4 photos |

**General vibe (no screenshots):** a social short can use made-up cards for a made-up customer. Never show made-up figures as if they were real ones about my product.

**Does not make:** explainer, thought leadership, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up assistant called "Ambrelow" that works overnight for a made-up sea-salt works called "Hollin Salt". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (36 s, 16:9, with the style's music) | Watch it first, start to end. Pull a frame every quarter second through the collage and the last montage |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moments caught mid-move | The target for the opening shape, the collage, the crystals, the giant number, the wall and the strips |
| `kit/` | The code for every scene | Start from this code. Change the words, cards, pictures and product; keep the timing, the grain, the dots and the easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product, my words and my customers' world, not our salt works.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, turn the three card columns into two and give the night landscape 8 strips.
- **Chat stage.** Warm pale grey `#EFEDEB`, almost flat. The assistant's bubble is white, the person's is `#DFDAD4`. Corners 14 to 20 px.
- **Gradients.** Pearly and pale: lilac, pink, apricot, a little mint and yellow. Colours melt slowly. Fine grain, about 3%, new on every frame. Never neon, never dark.
- **The meridian.** One sharp line where two gradients meet. Upright or level. It is the only hard edge in the picture.
- **The dots.** Small white circles, 18 to 26 px at 1080p, two to four on every glowing shape or line. They always ride an edge.
- **Shapes.** Soft dishes, arches and one orb, each with a bright rim and a coloured glow around it.
- **Report cards.** Flat colour, square corners: sage `#CBD78F`, cream `#F2EFD3`, lilac `#C4C3F3`, coral `#F28A5B`. One serif title, one or two mono labels, one simple chart made of small crystals.
- **Photos.** Soft warm light, one subject, muted colour.
- **Night.** One landscape from a still camera, cut into 14 vertical strips with no gaps. Each strip runs a little behind the one to its right. One small moon crosses them on a curve.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Talk:** Host Grotesk, weight about 380, tracking -0.025em. 42 to 52 px in bubbles, about 236 px in the giant bubble, 142 to 158 px on a gradient (at 1080p): white on warm gradients, dark violet `#2E2D55` on cool ones.
- **Work:** Instrument Serif, tracking -0.022em, for report titles and big numbers. 1240 px when one number fills the frame.
- **Labels:** Spline Sans Mono, capitals, 13 to 21 px, or 58 px in a running list.
- All three are free on Google Fonts.

## Motion and pacing

- **Everything cuts on the beat or half beat.** The example runs at 130 beats a minute, so one beat is 0.46 seconds and every scene lasts 8 to 15 beats.
- **Fast then slow:** each shot does most of its move in the first third of a second (ease-out), then drifts until the cut.
- **Shape opens:** from a small eye to most of the frame in 0.4 seconds, turning as it goes. One line of words lands per beat beside it. In the last 0.6 seconds the camera dives into its warm centre.
- **Collage:** pictures pop on around one quiet status line, about one every 0.23 seconds, no fades, then leave in the same order.
- **Typing:** 11 letters a second when giant, about 56 a second in a normal bubble.
- **Giant number:** rolls up like a counter in one second while a list of labels steps past it. A coral block marks the current line.
- **Finished pages:** rise 46 px and grow from 94% to 100% in 0.55 seconds, then fan out over the horizon.
- **Wall:** three columns, neighbours sliding opposite ways, settling from 116% to 100%, top and bottom edges blurred.
- **Night:** dusk to dawn in 4.6 seconds, right to left. The status line changes every two beats. The camera never moves.
- **Montage:** seven close-ups, half a beat each, straight into the logo.
- **Never** fade between scenes. The night landscape is the only slow change.
- **Pacing:** about 40 hard cuts a minute, with one calm chat between busy parts.

## Sound

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. With a voice, keep the music about 14 dB quieter than it.
- **Music:** light, bright electronic music with a clear beat. Use `sounds/music.ogg` unless I ask for a new one. With another track, find its tempo first and change `B` in `kit/moves/pm.js` and `kit/assemble.py`.
- **Sound effects:** none. The cuts land on the beat, so the music marks them.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: one typed request, a gathering moment, the finished brief, a wall of other results, one chat where the person asks for something overnight, the night with four or five short status lines, a morning note and the closing line. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Beat sheet.** Give every scene a whole number of beats and list each picture, card and screen it needs. Save it as `storyboard.md`.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one.
4. **Stills.** Render one still per scene at full size (`kit/cap.py` takes a list of frames).
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Pictures.** Render the photos and the night landscape with `kit/blender/`, or use my photos.
7. **Scenes.** Render every frame with `kit/cap.py`.
8. **Voice,** if there is one, in one take with word timings. Fit the beats to it.
9. **Join and mix** with `kit/assemble.py`.
10. **Check** the list below, frame by frame at each cut.
11. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do put two to four small white dots on the edge of every glowing shape, and let them travel.
- Do cut hard on the beat, then let each shot drift slowly.
- Do add fine grain to every gradient.
- Do jump between far and very close: a full card, then one giant number.
- Do keep the serif for finished work and the sans for conversation.
- Do save the night landscape for one slow moment near the end.
- Don't fade between scenes. Only the landscape changes slowly.
- Don't use neon or dark gradients. They stay pale and pearly.
- Don't fill the gradients with text. One short phrase, or one or two bubbles, is enough.
- Don't scatter dots at random. Each one sits on an edge or a line.

## Style values

```yaml
style: Pearl Meridian
format: 16:9
beat: { bpm: 130 in our example, every cut on a beat or half beat }
stage: { chat: "#EFEDEB", prompt: "#F1F1EE", wall: "#E9E7E2" }
colour:
  ink: "#24221F"
  apricot: "#FFB468"
  pearl-pink: "#F9C9DE"
  lilac: "#C4C3F3"
  sky-pearl: "#B0CDE8"
  sage: "#CBD78F"
  cream: "#F2EFD3"
  coral: "#F28A5B"          # swap for your brand's accent
  grain: 3% fine noise, new every frame
type:
  talk: Host Grotesk 380    # free, Google Fonts, tracking -0.025em
  work: Instrument Serif    # free, Google Fonts, tracking -0.022em
  labels: Spline Sans Mono  # free, Google Fonts, capitals
dots: { white, 18-26px at 1080p, 2-4 per shape, on the edge or the line }
motion:
  open: { 0.4s for most of it, ease-out, then drift }
  words: one line per beat
  typing: { giant: 11 letters/s, chat: 56 letters/s }
  collage: { one picture every 0.23s or so, no fades }
  highlight: { coral block on the current line of the list, 14 lines/s }
  card: { rise 46px, 94% to 100%, 0.55s }
  strips: { 14, right to left, dusk to dawn in 4.6s, camera still }
  montage: { 7 close-ups, half a beat each }
sound: { music only, -14 LUFS, no effects }
```

## Checks

- Every cut lands on a beat or half beat.
- Every gradient has grain and shows no bands.
- Every dot sits on an edge or on the line.
- The serif appears only on finished work.
- No text is cut off by accident: giant type runs off the frame on purpose, small ones never do.
- The night landscape has no gaps or jumps between strips and the camera is still.
- Numbers on cards agree with each other (54 pans, 46 ready by Friday, eight that wait).
- Music only, about -14 LUFS, and it fades out under the logo.
