# Azure Sunroom video style

A bright, friendly launch style for a helper or an AI feature inside an app. Huge plain words slide out from behind small white cards with a glowing blue edge, on a stage that fades from white to pale blue, then cyan, then mint. In between, a small white toy carries the logo through a warm sunny room, made in 3D. Scenes shrink into frames, slide away and fold into the next thing, so there is almost never a cut.

## At a glance

| | |
|---|---|
| **Good for** | Launches of a helper, an assistant or a new feature inside an app people already use, 25 to 75 seconds. |
| **Not good for** | Serious or very technical films, and anything with no app or screen to show. |
| **Best audience** | Everyday users and small teams, on a launch post, YouTube, a home page or in the app itself. |
| **Pros** | Warm and easy to follow. Works with no voice, and every tool besides Claude is free. |
| **Cons** | The sunny room is made in 3D, so the first render takes over an hour without a graphics card. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/azure-sunroom
```

Then open and look at every image in `styles/azure-sunroom/reference/` and pull a few frames from `styles/azure-sunroom/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/azure-sunroom/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| The agent | **Claude** (Claude Code, on Opus 5.6, because it writes the 3D scene) | Required |
| The sunny room and the toy ride | **Blender**, run through Python (`bpy`), starting from `kit/ride.py` | Required, free |
| Words, cards, windows and glow | **Code: HTML, CSS and SVG in Chrome**, filmed frame by frame with Playwright, starting from `kit/film.html` | Required, free |
| Your product screens | Screenshots you send, redrawn as clean light screens in code | Made-up screens in the same style (general vibe only) |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, or record the script yourself |
| Assembly | ffmpeg, Python with Pillow, the Figtree font (in `kit/fonts/`) | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, product demo, explainer (of a product), social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), one real request the helper handles and what it does step by step, and 3 to 6 product screenshots (1600 px wide or more) | Brand colours, an idea for the toy |
| Product demo | The same as a promo, plus one screenshot per step of the flow | Real figures for the cards |
| Explainer | Product name, the idea in one line, one request | A logo, screenshots |
| Social short | Product name and one request | A logo, one screenshot |

**General vibe (no screenshots):** an explainer or social short can use plain made-up screens. Never show made-up figures as if they were real ones about my product. A promo or demo always needs my real screens; redraw them in code so the text stays sharp.

**Does not make:** thought leadership with no product, or testimonials (no faces). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up helper called "Pellowin" inside the bookings app of a made-up paddle tour company. Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (28 s, 16:9, with music) | Watch it first, start to end. Pull a frame every half second to see how each move builds |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moves caught halfway | The target for each move |
| `kit/` | The code for the ride and the whole film | Start from this code. Change the words, screens, logo and toy; keep the timing and easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product, my words and my screens, not our paddle tours.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 and 4:5, keep the card to 86% of the width, split the words into shorter lines and film the ride again at the new shape.
- **The stages.** White fading to pale blue `#C3D7FA` while the person asks, cyan `#8BDCFF` while the helper works, mint `#B9E4C6` when the person decides. Plain `#FDFDFE` while frames slide past.
- **Cards.** White, corners about 36 px, most with a thin glowing edge in blues that turns slowly round the card, `#4D8DFF` to `#74E4FF`.
- **The ride.** A small matte white toy with my logo on board, travelling through a bright room with wooden windows, a blurred green garden outside and low warm sun. The toy is sharp, the room is very soft. The track lights up blue where the toy is. Use a different toy from the cable car if another fits my story better.
- **If I said yes to a site's brand,** use its main colour for the button, the logo and the card glow, and pale tints of it for the stages. Keep the room warm.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Figtree (free, Google Fonts), always Regular for big words.
- **Big words:** about 205 px, near black `#1A1E22`, lower case, letters slightly tight (-0.035 em), two or three words a line. Often one line above the card and one below, partly hidden by it.
- **Words on the ride:** about 180 px, white, stacked in the empty corner with the room softly darkened behind them.
- **App text:** Regular to SemiBold, 20 to 45 px.

## Motion and pacing

- **A toy ride opens the film:** Ride: a toy cable car glides along at a steady speed while the camera follows. Glow: the cable lights up blue above the car, fading at both ends. Words: each line flies in from the right, out of a blur, in about 0.4 s. Order: top line first, bottom line about 0.4 s later. Cut: one hard cut, from a close view to a wide one, at 1.4 s.
- **The room shrinks into a window:** Shrink: full screen to about three quarters of the width in 0.3 s, with round corners and a blue glow. Rest: it holds for about 0.15 s, still playing. Leave: it speeds off to one side in 0.4 s. Follow: the app window slides in right behind it, fast then slow.
- **Big words slide in around the card:** Card: the request card shrinks into a small calendar in about 0.35 s. First line: rises from behind the top edge in 0.5 s, going from pale to black. Second line: comes up from below about 0.3 s later. Overlap: the card hides the foot of the first line and touches the second. Meanwhile: the Friday page lifts twice to peek at Saturday, while a small ring spins.
- **The ride folds into a glowing cable:** Fold: a wide strip of the ride squeezes down to one thin line in 0.5 s. Colour: the picture fades out on the way, and the stage turns cyan. Logo: the logo hangs from the line and runs along it in 1.35 s, tilting with the speed. Words: one short sentence is uncovered behind it. Stop: the logo swings a little, then settles.
- **The helper shows its steps:** Window: the app rises from below in 0.5 s. Panel: a steps panel follows 0.2 s later and overlaps one corner. Steps: each line spins, then ticks, about 0.5 s apart. Match: the booking lifts and moves to its new day while its step is still spinning.
- **The words step aside for one choice:** Stack: two lines arrive close together, 0.25 s apart. Aside: they shrink by about a third and move left in 0.4 s. Card: it slides in from the right in 0.5 s, and the drafts rise in one by one. Choice: the cursor drags a slider across in 0.4 s. Answer: the slider turns green with a tick.
- **Camera to the app:** the camera pushes in to about 2.35 times on one item in the window in 0.5 seconds, the cursor picks it, and the request card grows out of it. It then drifts in slowly while the request is typed, about 25 letters a second.
- **The end:** the last ride sits in a tall rounded window on one side, and the closing line and the name rise in beside it.
- **Pacing:** open on the ride for 4 to 6 seconds, then the app. Each pair of words holds 2 to 4 seconds. The ride comes back between product moments and closes the film beside the name. 25 to 75 seconds in all.

## Sound

Bright music carries it. There are no sound effects in our example.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. Tell me which voice you are using when you show the script. With a voice, keep the music about 14 dB quieter than it.
- **Music:** bright and bouncy, major key, about 120 to 150 beats a minute, no vocals. Use `sounds/music.ogg` unless I ask for a new one.
- **Sound effects:** none. If I ask for some, keep to two or three soft ones, on the send and on the last frame.
- **Mix:** about -15 LUFS, true peak -1.5 dB or lower. The levels used are in `kit/assemble.py`.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: a short line across the opening ride, the request, then three or four pairs of big words that each read as one sentence, the steps the helper takes, the moment the person decides, and one end line with the name. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per shot: the move, the words, the card or screen, the stage colour, the length. Save it as `storyboard.md`.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one and the 3D render time.
4. **Screens.** Redraw my screenshots as clean light screens in code (`windowUI()` and the card functions in `kit/film.html`).
5. **Sheet.** Render one frame per shot (one test frame of each ride at low quality), number them, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **The ride.** Put my logo on the toy in `kit/ride.py`, test one frame of each shot, then render all of them. Start this first, because it takes the longest.
7. **The film.** Change the words, screens and timings in `kit/film.html`. It draws any moment with `render(t)`. Look at a few stills of every scene before filming it all.
8. **Film and join** with `cap.py` and `assemble.py` (see `kit/README.md`).
9. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do split one short sentence across the card: one to three words above, one to three below.
- Do let the card hide a slice of the words, but keep them easy to read.
- Do give the app windows and cards the same thin blue glow, with its colours always moving round the edge.
- Do bring the ride back between product moments, always with the logo on board.
- Do change the stage colour when the story changes: blue to ask, cyan to work, mint to decide.
- Do turn one thing into the next: a scene into a frame, a card into a calendar, a room into a cable.
- Don't use bold words. The size does the work.
- Don't use words with a tail at the bottom, such as y or j, in the top line. The card hides the tail and they get hard to read.
- Don't light the room like a studio. It needs low sun and a very soft background.
- Don't crowd the screen. One card and one short sentence, or one window and one panel.
- Don't show the ride without a reason. It opens, links or closes.
- Don't copy the example's paddle tours, words, cable car logo or name. Copy the look.

## Style values

```yaml
style: Azure Sunroom
format: 16:9, 30 fps
stage:
  ask: "#FEFEFF to #C3D7FA, top to bottom, tilted a few degrees"
  work: "white with a cyan pool #8BDCFF on one side"
  decide: "white with mint pools #B9E4C6 in the corners"
  swap: "#FDFDFE plain, while frames slide past"
card: { fill: "#FFFFFF", radius: 36px at 1080p, edge: 4px ring + 14px soft glow, "#4D8DFF to #74E4FF", colours go round once every 4 s }
colour: { ink: "#1A1E22", button: "#1F63E6", done: "#1E9A55" }
type:
  font: Figtree              # free, Google Fonts
  big-words: { weight: 400, size: 205px at 1080p, spacing: -0.035em, lower case }
  ride-words: { weight: 400, size: 180px at 1080p, white }
  app: { weights: [400, 500, 600], size: 20-45px at 1080p }
ride:
  room: wooden windows, blurred garden, low warm sun, wooden floor
  toy: matte white, rounded, one glossy logo on board
  glow: the track lights up blue where the toy is
  lens: shallow focus, toy sharp, room soft
motion:
  word-fly-in: { from: 840px sideways at 1080p, blur: 45px to 0, time: 0.4s, gap: 0.4s }
  shrink-to-frame: { to: 76% width, time: 0.3s, rest: 0.15s, slide-off: 0.4s }
  grow-from-frame: 0.33s
  tuck: { first: rises 138px at 1080p from behind, 0.5s, second: 0.3s later, out: 0.3s fade }
  fold-to-cable: 0.5s, then the logo runs along it in 1.35s and uncovers the words
  words-step-aside: { to: left, 70% size, time: 0.4s, card slides in from the right: 0.5s }
  camera: { push in to one booking: 2.35x in 0.5s, slow drift while typing }
  typing: about 25 letters a second
pacing: { pair of words: 2-4s, ride: 2-6s, total: 25-75s }
sound:
  music: { bright and bouncy, major key, no vocals }
  sfx: none
  master: { loudness: -15 LUFS, true-peak: -1.5dB }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/azure-sunroom/) again and compare: every move in your video matches its clip there.
- Every pair of words reads as one sentence, and no line is hidden so far that it is hard to read.
- Settled words and cards don't shake (see "Nothing ever shakes" in `playbook.md`).
- The logo is on the toy in every ride, sharp and the right way round.
- App text reads at phone size.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
