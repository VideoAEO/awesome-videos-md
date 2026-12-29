# Countdown Duel video style

A vertical short that settles an argument with a race. A host sets the job, two contestants appear as white figures and then for real, giant metal numbers flicker on behind their heads, a clock falls on the wall, and each contestant's screen floats above them until the clock turns into the score.

## At a glance

| | |
|---|---|
| **Good for** | Shorts, Reels and LinkedIn videos of 40 seconds to 2 minutes that compare two ways to do a job. |
| **Not good for** | Topics with only one side, and tests you have not really run. |
| **Best audience** | People choosing between two ways of working. |
| **Pros** | A race gives people a reason to stay to the end. The room and contestants can be built free in Blender. |
| **Cons** | You need a fair test with a real result, and screens from both sides. |

You are building a finished vertical short in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/countdown-duel
```

Then open and look at every image in `styles/countdown-duel/examples/keyframes/` and pull a few frames from `styles/countdown-duel/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/countdown-duel/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write who is on screen, what the clock says and which number or screen appears. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the numbers, clock, screens and captions timed to it, and quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Numbers, clock, screens and captions | HTML canvas filmed in Chrome, starting from `kit/duel.js` | Required, free |
| The room and contestants | Two real people filmed at one table, or the wooden pair in `kit/duel.py` (Blender) | Blender is free |
| Numbers behind a head | Robust Video Matting | Free |
| The host | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone |
| Voice | The voices in your footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts Anton, Montserrat, Inter and JetBrains Mono | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Social short | One job done two ways, the time limit, the result for each side, and a screenshot or recording from each side | Footage of the host (1080x1920 or larger, or an AI avatar), footage of two contestants who agreed to be filmed, a logo |

**General vibe:** the race must be real, with the real result. If I only want to see the look, use made-up numbers and say so in the description.

**How much face:** about 20 to 30% for the host, in visits of 3 to 5 seconds.

**Does not make:** product demo with no comparison, promo, testimonial, long explainer. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up receipt app called "Tillwren". The job, shops and numbers are invented. The host is a HeyGen digital twin and the contestants are wooden figures built in Blender.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (39 s, 9:16, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `kit/` | The code for the room, the contestants and every move | Start from this code. Change the job, words and footage; keep the type, timing and layouts |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my job, numbers and words, and my own product, not Tillwren, its coral mark or its receipts.

## Look

- **Frame.** Made for 9:16 at 25 frames a second. For 16:9, put the clock between the contestants and each screen beside its owner.
- **Host.** Full frame, exactly as filmed: no colour change. Three crops, 100%, 112% and 124%, with hard cuts between them.
- **Heads sit about 40% down.** The space above them belongs to numbers, the clock and screens.
- **Bottom fifth.** Leave it empty. Apps put their buttons there.

- **Plaster** `#C3BDB5`: the wall behind everything.
- **Timber** `#D3A672`: beams, table legs, warmth.
- **Metal white** `#FFFFFF`: giant numbers and the clock.
- **Metal shade** `#A9A5B6`: the dark band across each number.
- **Side one, navy** `#22385F`: the first contestant.
- **Side two, coral** `#F0592A`: the second contestant, and the app.
- **Caption black** `#08090B`: the small caption box.
- **Error red** `#E5484D`: only for what goes wrong.

### On-screen type (set in code)

- **Giant number:** Anton, 400 to 900 px. One fact about a contestant. It sits behind the head.
- **Number label:** Anton, 68 to 150 px. Two or three words that say what the number counts.
- **Clock:** Montserrat ExtraBold, 300 px, 250 px in close-ups. Minutes and seconds. Always the biggest thing on screen while it runs.
- **Caption:** Inter SemiBold, 47 px, letters set tight. Two to four words in a black box with round corners.
- **App screens:** Inter, 28 to 36 px. Real, readable rows. Never grey filler.
- **Code or commands:** JetBrains Mono, 25 px. Only on the small glass panels.

## Shot types

1. **The question.** The host fills the frame. A giant number stands behind the head.
2. **The line-up.** Both contestants stand side by side. Each gets one number.
3. **The start.** Both sit at one table. The clock hangs huge on the wall behind them.
4. **The hands.** A close-up of the work, with the clock still running.
5. **The screen.** One contestant, with their screen floating above their head.
6. **The score.** Hands off the keys. The clock turns into two results.

## Motion and pacing

The room moves slowly, and everything placed on top arrives in under a third of a second.

- **The number behind the head.** Flicker: The number flashes on for 2 frames, goes off for 3, then stays, like a lamp warming up. Behind: It sits behind the head and in front of the wall, so the person looks bigger than the fact. Label: A few small words land about 0.3 s later. Leave: It burns out to a white blur in 5 frames, just before the next line.
- **The white figure.** Empty: Hold on the empty spot for about half a second. Flash: A solid white cut-out of the person glows there for about 0.3 s. Swap: The real contestant replaces it with no fade. Second one: The other contestant arrives the same way, on the words that introduce them.
- **Panels gather round the host.** Build: Six small dark glass panels fade in one by one, 0.3 to 0.5 s apart. Tilt: The left ones turn right and the right ones turn left, as if they curve round the host. Alive: Bars grow, commands type and a counter climbs as each panel lands. Gone: All of them vanish on one cut, on the word that ends the thought.
- **The clock starts.** Hang: The full time appears while the rules are read out, and does not move. Go: It starts to fall on the word "Go". The contestants move on the same frame. Wall: It hangs behind the two heads, on the wall. If you filmed real people, it can sit in front at chest height. Skip: Then race through the minutes over a close-up of the hands.
- **The screen above the head.** Appear: The contestant's screen appears above them. It lifts 44 px in a quarter of a second. Overlap: The top of the head covers the edge of the screen, so both feel like one place. Work: The rows fill at typing speed while the contestant types below. Break: The mistake happens on the screen first. Then the caption names it.
- **The clock becomes the score.** Zero: The last two seconds tick by, then a white flash of 3 frames. Hands: As the clock hits zero, one throws both hands up and the other holds their head. Count: Swap the clock for two giant results, which count up in 1.2 s. Catch: A small white tag then shows what the winner still has to fix.
- **Pacing:** a cut about every 3 seconds. In a video over a minute, spend under a fifth of it on the rules. Our 39 second example spends about a third.

## Sound

- **Voice:** leads everything. Put each number, figure and screen on the word it belongs to.
- **Music (optional):** 18 dB or more quieter than the voice. Stop it dead when the clock hits zero.
- **Sound effects:** none needed.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Ask me for the job, the two sides, the time limit and the real result. Then two columns: what is said, and what is on screen. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types.
3. **Cost check.** The room and graphics spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Host and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Contestants.** Cut out my filmed people, or render the wooden pair with `kit/duel.py`.
8. **Build** each move from `kit/duel.js`, each caption on its spoken words.
9. **Render** with `kit/cap.py`, join with ffmpeg and add the voice.
10. **Check** a frame every half second: nothing over a face, no clipped words, the clock never jumps backwards.
11. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do give both sides the same job, the same time and the same table.
- Do give each side one colour and one number.
- Do keep the clock on screen in every race shot, unless a screen or icons need the space.
- Do show the real screen above the person who is using it.
- Do let the winner have one flaw. It makes the result easier to believe.
- Do say the lesson in one line at the end.
- Don't run two giant numbers and a clock at the same time.
- Don't put a number in front of a face.
- Don't fake the result. Run the race for real and show what happened.
- Don't fill an app screen with grey bars. People pause to read it.
- Don't film someone who has not agreed to be in the video.
- Don't change the colours of the host's footage. Use it as filmed.
- Don't copy the example's words, numbers or name. Copy the look.

## Style values

```yaml
style: Countdown Duel
format: 9:16, 1080 x 1920, 25 fps
colour:
  room: { plaster: "#C3BDB5", timber: "#D3A672", table: "#F1EFEB" }
  number: { top: "#FFFFFF", band: "#A9A5B6 at 60%", bottom: "#FFFFFF" }
  side-one: "#22385F"
  side-two: "#F0592A"
  caption: { box: "#08090B", text: "#FFFFFF" }
  error: "#E5484D"
type:
  number: Anton                  # free, Google Fonts
  clock: Montserrat ExtraBold    # free, Google Fonts
  captions-and-screens: Inter    # free, Google Fonts
  number-size: 400-900px
  label-size: 68-150px
  clock-size: 300px, 250px in close-ups
  caption: 47px SemiBold, letter-spacing -1.9px
layout:
  heads: about 40% down the frame
  numbers-and-screens: top 40%, behind the head
  caption: { y: 1392-1500px, centred, 2-4 words }
  empty-zone: below 1560px
moves:
  room: { slow push, 3-5% over the shot }
  white-figure: { on for 7 frames, glow 26px, then a hard swap }
  number-in: { on 2 frames, off 3, on }
  number-out: { white blur, 5 frames }
  panels: { 6, about 0.3-0.5s apart, turned 22-32 degrees }
  screen-in: { rise 44px, 0.24s }
  icons: { 0.2s each, small overshoot, 0.4s apart }
  score: { count up 1.2s }
  captions: hard swap
host: { as filmed, crops: [100%, 112%, 124%], hard cuts only }
pacing: { cut every 3s on average, rules under a fifth of a video over a minute }
sound:
  voice: leads all the way
  music: optional, 18dB or more under the voice
  sfx: none needed
  master: { loudness: -14 LUFS, true-peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/countdown-duel/) again and compare: every move in your video matches its clip there.
- The result on screen is the real result.
- Every number sits behind the head and can still be read.
- Each side keeps its colour from start to end.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
