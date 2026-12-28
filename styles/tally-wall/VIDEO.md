# Tally Wall video style

One dark glass card tells the story, then the camera backs away until it is one of a hundred. Cards turn red as the count climbs, so people see the number before they read it. A presenter asks the question between the walls. Vertical, dark, and built around one number.

## At a glance

| | |
|---|---|
| **Good for** | Vertical shorts built on one strong number: a survey result, a test, a before and after. 30 to 100 seconds. |
| **Not good for** | Stories with no number, bright or playful brands, long tutorials. |
| **Best audience** | B2B and tech viewers on Shorts, Reels, TikTok and LinkedIn. |
| **Pros** | The number is seen, not just read. Everything but the face is drawn in code, so it costs no credits. |
| **Cons** | Needs a real number you can back up. The walls are plain without a clear story on the first card. |

You are building a finished vertical video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/tally-wall
```

Then open and look at every image in `styles/tally-wall/reference/` and pull a few frames from `styles/tally-wall/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/tally-wall/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write what gets drawn. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the voice, the walls and cards timed to it, and very low music only if I want it, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| The presenter (optional) | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone, or leave the face out |
| Cards, walls and the drawn scene | HTML canvas filmed in Chrome, starting from `kit/` | Required, free |
| Voice | The voice in the presenter footage, or **ElevenLabs** with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts Montserrat, Inter and Outfit | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Social short | The topic, and one real number with its source | Presenter footage (1080x1920, or an AI avatar), a logo, two or more numbers to compare |

**General vibe:** use a made-up app and people inside the cards. Never show made-up figures as if they were real. If a number is an example, say so on screen, as ours does.

**How much face:** about 30%, at the start, in the middle and near the end. It also works with no face.

**Does not make:** product demo, promo, long explainer, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up quoting app called "Pennifold". The presenter is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (36 s, 9:16, no sound) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for every move | Start from this code. Change the words, cards and layouts; keep the glass, the walls and the timing |

The video in `examples/preview.mp4` is the source of truth for the look. It packs every move into 36 seconds, so it is busier than a real video.

Copy the look, not the content: use my words and my numbers, not our quotes and trades.

## Look

- **Frame.** 1080x1920 at 30 frames a second. For 16:9, put the number to the left of the wall instead of above it.
- **Presenter.** Exactly as filmed: no colour change, no dark corners.
- **Glass card.** Dark, with a lit rim that is brightest at the top, light falling inwards and one bright spot on the top edge. Your mark sits in the corner.
- **Walls.** One hundred tiny copies of the card. The number of red cards always equals the number on screen.
- **Colours.** Stage `#050507`: the background behind everything. Card blue `#171531`: a tiny card before its result is in. Pale line `#A7ABE0`: card outlines and the bars inside them. Glass blue `#2B3559`: panels inside the big card. Bad red `#3A110E`: a tiny card that went wrong. Red line `#C94A3E`: outline and bars on a red card. Coral `#FF6B57`: the big number, and the moment a quote is lost. Apricot `#F2A05C`: your mark.

### On-screen type (set in code)

- **Captions:** Montserrat ExtraBold, 44 px. White capitals, one short line, about 80% down the frame. A soft dark strip sits behind it when cards pass under.
- **Big number:** Outfit Light, 130 to 150 px. Coral with a soft glow, above the wall.
- **Band numbers:** Outfit Light, about 76 px. The same coral, one at the end of each band.
- **Card headings:** Inter SemiBold, 36 to 48 px. White.
- **Card text:** Inter Regular, 34 to 40 px. White, or pale blue for small details.
- **Wall labels:** Inter SemiBold, 30 to 48 px. White, above each wall or band.

## Shot types

1. **Straight to camera.** The presenter fills the frame. Only a caption on top.
2. **Glass app card.** A dark card with a lit rim. Your mark sits in the corner, with one or two panels below.
3. **Wall of a hundred.** Ten by ten tiny cards. The number above always matches the red ones.
4. **Drawn scene in a card.** A simple night scene that turns from blue to red when things go wrong.
5. **Two walls compared.** The same hundred cards twice, side by side, with a number over each.
6. **Stacked bands.** Four groups, a hundred tiny cards each, with a name and a number.

## Motion and pacing

- **One card becomes a hundred.** Turn: the card goes from blue to red in about 0.45 s. Pull back: the camera backs away for about 2.7 s, 3.5 s in the original. Spread: cards turn red outwards from the first one, each in 0.25 s. Count: the number only goes up when a card turns red, and it stops when the wall does.
- **One wall splits in two.** Start: so close that the cards run off every edge. Pull back: about 1.5 s to show the full wall. Split: it slides apart in about 0.75 s, then each half gets a label. Fill: red climbs one side from the floor. The other side gets only a few.
- **Panels swell open on glass.** Pull back: from the mark in the corner to the whole card in 1.5 s. Swell: a panel grows from a soft blob to a crisp box in about 0.5 s. Words: they fade in 0.2 s later, once the box is still. Highlight: a pale blue bar sweeps over the key words in about 0.55 s.
- **The room turns red.** Light: the screen wakes up in 0.25 s and lights the room. Banner: a small glass banner pops in with the news. Time: the clock runs through the night in 1.5 s. Turn: red light spreads out from the screen in about 0.5 s.
- **Four bands, same story.** Start: close on the first band. Pull back: about 2 s, while a new band appears every 0.4 s. Fill: red runs out from the middle of each band in about 1 s. Number: each one counts up with its own band.
- **Face, then a hard cut.** Face: the presenter asks a question. No graphics, only a caption. Cut: a straight cut, with no fade or wipe. Land: the next picture is already moving when it arrives.
- **Cuts:** few, about five a minute. One long camera move carries each idea.

## Sound

- **Voice:** leads everything. Turn the first card red on the word that says it went wrong.
- **Music (optional):** very low, or none.
- **Sound effects (optional):** one soft low sound when the first card turns red. None in our example.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Start with the number and its source. Two columns: what is said, and what is on screen (face, card, scene, wall or bands). Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Show one card properly, then the wall made of that card. Use the six shot types.
3. **Cost check.** The graphics spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Presenter and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Draw.** Build each scene from the closest one in `kit/scenes.js`. Time every turn to red to the voice.
8. **Render** with `cap.py`, then join with `assemble.py` and add the voice.
9. **Check** a frame every half second: captions readable, no clipped words, red cards equal to the number.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do show one card properly before you show a hundred.
- Do make the red cards match the number exactly.
- Do keep red for one meaning through the whole video.
- Do keep captions in one place, one short line at a time.
- Do cut to your face for the question, then cut straight back to the cards.
- Do say where your real numbers come from, on screen or in the description.
- Don't use made-up numbers as if they were real.
- Don't add charts, icons or a second colour code to the wall.
- Don't fade between shots. Cut, or keep the camera moving.
- Don't shrink the cards so far that you can no longer see they are cards.
- Don't tint the presenter to match the blue. Leave the footage as filmed.
- Don't copy the example's words, numbers or name. Copy the look.

## Style values

```yaml
style: Tally Wall
format: 9:16, 1080x1920, 30 fps
colour:
  stage: "#050507"
  card: { blue: "#171531", line: "#A7ABE0", red: "#3A110E", red-line: "#C94A3E" }
  glass: { top: "#38353F", middle: "#141B2C", panel: "#2B3559" }
  number: "#FF6B57"
  mark: "#F2A05C"        # swap for your brand colour
type:
  # all three are free on Google Fonts
  captions: { font: Montserrat, weight: 800, size: 44px, capitals, white, centred, y: 80% }
  app: { font: Inter, weight: 400-600, size: 34-48px }
  number: { font: Outfit, weight: 300, size: 130-150px (76px on bands), soft red glow }
glass-card: { radius: 56px, rim: 2.4px brightest at the top, light falls inwards, one bright spot on the top edge }
wall: { cards: 100, grid: 10x10, 5x20 or 25x4, gap: 8px, red cards = the number }
motion:
  pull-back: { time: 2.7-3.5s, ease in and out, never stops half way }
  card-turns-red: { time: 0.25s, spreads outwards from the first card }
  big-card-turns-red: { time: 0.45s }
  panel-swell: { time: 0.5s, corner radius 110px to 26px, words 0.2s later }
  highlight: { sweep: 0.55s }
  split: { time: 0.75s }
  captions: { swap whole lines, no animation, soft dark strip behind when cards pass under }
pacing: { hard cuts: 5 a minute, presenter: ~28% }
sound:
  voice: leads
  music: none, or very low
  master: { loudness: -14 LUFS, true-peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/tally-wall/) again and compare: every move in your video matches its clip there.
- Count the red cards in each wall. They equal the number shown.
- Every number is real and has a source, or the screen says it is an example.
- No caption is lost against the cards behind it.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
