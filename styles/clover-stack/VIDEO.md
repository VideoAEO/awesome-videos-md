# Clover Stack video style

One chart carries almost the whole video. Thousands of small green blocks on grey paper fall into place, change shape, go under a magnifying glass and grow out of the top of the frame, in one long take with no cuts. Voice led.

## At a glance

| | |
|---|---|
| **Good for** | Showing who or what takes most of a total: customers and revenue, posts and views, products and profit. YouTube videos from 2 to 12 minutes. |
| **Not good for** | Software demos, quick promos, and topics with no numbers. |
| **Best audience** | Curious viewers and buyers who trust a clear chart. |
| **Pros** | One picture carries the whole video, and the gap between what people expect and what is true is easy to see. No image credits to buy. |
| **Cons** | Needs real data with a source, and a strong voice and script. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/clover-stack
```

Then open and look at every image in `styles/clover-stack/examples/keyframes/` and pull a few frames from `styles/clover-stack/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/clover-stack/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the voice says, from my content and my numbers, and beside each line write what the chart does. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the voice, the chart moves timed to it, and quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Chart, blocks, words and moves | HTML canvas filmed in Chrome, starting from `kit/cs.js` | Required, free |
| Engraved objects | The pictures in `kit/art/`, or new ones drawn with `kit/engrave.py` | Free |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the font Montserrat | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer, thought leadership.

| Type | Required assets | Optional assets |
|------|-----------------|-----------------|
| Explainer | One total, how it splits into about 100 parts, and where the numbers come from | What people expect the split to be (a survey or your own guess), a logo |
| Thought leadership | The same, plus the one point you want people to remember | The same |

**General vibe:** the chart must use my real numbers, with sources on the last page. If I only want to see the look, use made-up ones and say so on screen.

**How much face:** none. There is no presenter in this style.

**Does not make:** product demo, promo, testimonial, social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example, for a made-up company called "Quillowby" that studied 100 blog posts. Every number is invented.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (57 s, 16:9, quiet music, no voice) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it | Check every frame you make against them |
| `kit/` | The code for every move | Start from this code. Change the numbers, words, shape and objects |

The video in `examples/preview.mp4` is the source of truth for the look. Copy the look, not the content: use my subject, my numbers and my words, not Quillowby, its book shape or its blog posts.

## Look

- **Paper.** Grey, lightest in the middle, with soft dark edges. A faint shape of the subject sits behind everything.
- **Blocks.** One block is always the same amount, and the bottom corner says how much.
- **Colour jobs.** Green is what is being counted, plus one line of the title. The five group colours stay in the row of marks.

- **Paper** `#D8D8D8`: The middle of the page, where you read.
- **Paper edge** `#969696`: Soft dark edges, all the way round.
- **Heading grey** `#878787`: Big words that sit behind the chart.
- **Clover** `#4B8240`: Every block. One block is always the same amount.
- **Pale clover** `#BCD1B8`: The ghost of an older chart shape.
- **White** `#FFFFFF`: Words on green, and the first ghost shape.
- **Ink** `#3F3F3F`: Small numbers and labels.
- **Night** `#3E3E3E`: The paper after dark, near the top of the climb.
- **Brick** `#B3402F`: Marks 1 to 20.
- **Amber** `#C07A22`: Marks 21 to 40.
- **Leaf** `#5B8A2C`: Marks 41 to 60.
- **Teal** `#1F7F86`: Marks 61 to 80.
- **Indigo** `#34408F`: Marks 81 to 100.

### On-screen type (set in code)

- **Heading, big word:** Montserrat Black, 140 px at 1080p. Grey, capitals, tight.
- **Heading, small lines:** Montserrat Bold, 52 to 56 px at 1080p. Grey, normal capitals, above and below the big word.
- **Title:** Montserrat Bold and ExtraBold, 168 px, then 52 px in the corner. Grey, white and green, one colour for each line.
- **Numbers on blocks:** Montserrat Black, 104 px at 1080p. White on green, soft shadow.
- **Small labels and values:** Montserrat Medium and Bold, 20 to 30 px at 1080p. Dark grey. Group names are in quote marks.
- **Footer:** Montserrat Medium and Bold, 21 px at 1080p. Bottom left: video name, a line, then the chapter in capitals.
- **Climb numbers:** Montserrat ExtraBold, 230 to 560 px at 1080p. Barely darker than the paper.

## Shot types

1. **The title on paper.** Three stacked lines over a faint shape of the subject. Ours is an open book.
2. **Falling blocks.** A shape made of 4,000 blocks comes apart and lands as a chart.
3. **Three shapes at once.** The real chart in front, with the older shapes left behind as ghosts.
4. **Under the glass.** A magnifying glass shows the small end of the chart.
5. **The climb.** The camera rides up one column. A drawn pencil points at the running count.
6. **The balance.** Two piles of the same blocks, weighed against each other.

## Motion and pacing

There are no cuts. Each move starts from the picture the last one left behind.

- **A crowd becomes a line.** Scatter: 100 marks fade in over the faint shape, in about 0.6 seconds. Walk: They drift down to one row, left side first. The whole crowd takes about 4 seconds. Settle: Each mark lands with a tiny bounce. Colour: Once in line, they turn into five colour groups of twenty.
- **Blocks rain into a chart.** Hold: The shape sits still with one number on it, then shrinks slightly. Fall: Blocks let go from the bottom row up and drop into the columns. About 4.8 seconds from first to last. In the air: Each block tips a little as it falls and lands flat. Count: No block is added or lost, so the total stays the same.
- **The chart changes its mind.** Change: The columns slide to a new shape in 0.5 to 1.2 seconds. It can sweep from one side to the other. Loose blocks: A small flock flies across from the tall side to the low side. Ghosts: The old shape stays behind, first white, then pale green, with its name on it. Heading: The words blur out and the new ones blur in. A shine runs through the big word in about 0.7 seconds.
- **A magnifying glass along the small end.** Arrive: The glass slides in from the side in about 0.7 seconds. Slide: It moves along the base and stops along the way. The picture inside is a little over 2 times larger. Point: A drawn pencil comes in to mark the last number. Total: The small end turns white, and a bracket opens to show its share.
- **A ride up the tallest column.** Count: The running number stays at one height, while the chart slides down past it. Stops: The ride slows down and rests at each landmark, then speeds up again. Depth: Huge, faint numbers, clouds and a balloon pass by, blurred by the speed. A thin ruler on the right shows how far up you are. Night: Near the top, the grey paper turns into a dark sky, with a book drawn in stars.
- **Two piles on a balance.** Pour: The tall column empties onto one side, block by block, and the balance tips. Answer: The smallest items fall onto the other side while a count goes up. Level: The balance sways once or twice, then rests level. Say it: White words on the green piles: 1 post, 86 posts.
- **Pacing:** something small moves every few seconds. Put the short answer first and the long climb about two thirds of the way in.

## Sound

- **Voice:** leads everything. Land each move on the words that name it.
- **Music (optional):** about 18 dB quieter than the voice.
- **Sound effects:** optional and soft, only when blocks land.
- **Mix:** -16 to -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Check my numbers first: the parts must add up to the total. Then two columns: what the voice says, and what the chart does. Go from what people expect, to what is true, to why it matters. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Stops.** Split the script into stops along one take, using the shot types above.
3. **Cost check.** The picture spends no credits. Tell me the cost of the voice, if I use one.
4. **Stills.** One finished still per stop, made with the kit and my real numbers.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Record or make it. Get the time of every spoken word.
7. **Numbers.** Put mine into `UNIT`, `TOTAL`, `HOPE`, `GUESS` and `REAL` at the top of `kit/cs.js`. Every label is worked out from them.
8. **Times.** Set the start and end of each part in `T` so each move lands on its words.
9. **Subject.** Redraw `bookPath` as the shape of my subject, and change the marks in `page`.
10. **Render** with `kit/cap.py`, then join with `kit/as.sh` and add the voice.
11. **Check** a frame every half second: no word over another, no number that disagrees with the voice, no sudden jump between two frames.
12. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do pick one number to break into blocks, and say what one block is worth.
- Do keep the same blocks from start to end. Move them, never swap them.
- Do show what people expect first, then what is true.
- Do leave the old shape behind as a ghost, so the gap is easy to see.
- Do let the tallest column run off the top. That is the promise of the climb.
- Do use real data, and put your sources on the last page.
- Don't cut to a different picture. Move the blocks instead.
- Don't spread green around. Beyond the blocks, one title line is enough.
- Don't put a big heading over the blocks. Use the empty side of the chart.
- Don't shrink the chart to fit the tallest column.
- Don't change the scale without showing it.
- Don't copy the example's words, numbers or name. Copy the look.

## Style values

```yaml
style: Clover Stack
format: 16:9, 1920x1080, 30 fps
paper: { middle: "#D8D8D8", edge: "#969696", shape: faint outline of the subject, 17% grey }
night: { middle: "#3E3E3E", edge: "#161616", stars: small, white }
block: { colour: "#4B8240", size: 14.2x5.8 px, column step: 16 px, row step: 8.6 px, extra gap every 10 columns: 2 px }
ghosts: { first: white 50%, second: pale green 33%, line: 4 px }
marks: { count: 100, groups of 20: ["#B3402F", "#C07A22", "#5B8A2C", "#1F7F86", "#34408F"] }
type:
  font: Montserrat
  heading: { small: 700 56px, big: 900 140px, small: 700 52px, colour: "#878787" }
  title: { size: 168px, corner copy: 31% size, stays all video }
  on blocks: { 900, 104px, white, soft shadow }
  footer: { 500 and 700, 21px, bottom left }
objects: { look: engraved in black and white, soft shadow, ours: pencil, magnifying glass, clouds, balloon, balance }
motion:
  marks fade in: 0.6s
  marks to line: 3 to 4s, one side first
  blocks fall: 4.8s, bottom row first (ours 2.8s plus the last drops)
  change shape: { 0.5 to 1.2s, slow at both ends, ghost stays }
  heading swap: 0.4 to 0.55s, blur out then in
  shine: 0.7s
  magnifying glass: { enters 0.7 to 1s, zoom: 2.35x }
  climb: { count stays at one height, rest at landmarks, vertical blur when fast }
  balance: { tips while blocks land, small sway at the end }
pacing: { real cuts: 0, something moves every few seconds }
sound:
  voice: leads
  music: quiet, about 18 dB under the voice
  sfx: optional, soft, on landings only
  master: { loudness: -16 to -14 LUFS for YouTube, peak: -1 dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/clover-stack/) again and compare: every move in your video matches its clip there.
- The blocks add up to the total in every shape of the chart.
- Every number said matches the screen, and the sources are on the last page.
- Text never shakes or drifts.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
