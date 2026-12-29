# Shelf Sorter video style

A vertical short where one person sorts a list into three columns. The board stays above their head and fills up as they talk. Each item pops in beside the face, then flies up to its column. At the end the board turns into three shelves with a total. Voice led, with quiet music.

## At a glance

| | |
|---|---|
| **Good for** | Shorts, Reels and LinkedIn videos of 30 to 120 seconds that rank or sort a list: tools, habits, tactics, meetings, mistakes. |
| **Not good for** | One single idea, stories and long lessons. |
| **Best audience** | People scrolling on a phone who want a clear opinion fast. |
| **Pros** | People stay to see where the next item lands. One locked camera shot is all the filming you need. |
| **Cons** | Needs a clip of someone talking, and a list of at least six things you have a real opinion on. |

You are building a finished vertical short in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/shelf-sorter
```

Then open and look at every image in `styles/shelf-sorter/examples/keyframes/` and pull a few frames from `styles/shelf-sorter/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/shelf-sorter/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write which item is being sorted, and which column it goes to. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the items, moves and captions timed to it, and quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Items, board, captions and every move | HTML canvas filmed in Chrome, starting from `kit/film.js` | Required, free |
| The speaker | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone against a plain wall |
| Voice | The voice in the speaker footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts Fraunces, Londrina Solid and Poppins | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Social short | A list of 6 to 13 things and the column each belongs in, and a clip of a person talking (1920x1080 or larger, head and shoulders, camera still, plain wall above the head) | Square or upright pictures of your items, your brand colours, your logo for the end card |

**General vibe:** a friend with strong opinions tidying a list. Draw each item as a simple object with its name on it. Never use another company's logo, or artwork or photos I don't own. Any number on screen must be mine.

**How much face:** recommend about 80% for this style. The speaker is on screen until the board turns into shelves.

**Does not make:** product demo, testimonial, long explainer. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up app called "Hourling" that tidies a team's calendar. The speaker is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (34 s, 9:16, music only) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `kit/` | The code for every item and move | Start from this code. Change the items, words and footage; keep the type, timing and layouts |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my list and my column names, not our nine meetings.

## Look

- **Frame.** Made for 9:16 at 25 frames a second. For 16:9, put the board on one half and the speaker on the other.
- **Speaker.** Colours exactly as filmed. The wall is extended upwards and fades to the dark board. The top of the hair sits just under the board.
- **Items.** One shape for all of them, each with its own strong colour, a simple picture and a short name.
- **Blur.** Only an item in flight is blurred, along its path. Everything that has landed is sharp and still.
- **My brand colours** can take the place of the three column colours. Keep the three easy to tell apart.

- **Night board** `#18142A`: behind the board, fading into the room.
- **Amber to coral** `#FF8B6B`: the first column. Starts at #FFD07A.
- **Pink to lilac** `#B9A2FF`: the second column. Starts at #F6B4E6.
- **Aqua to lime** `#B6EE7C`: the third column. Starts at #6FE3E0.
- **Butter edge** `#F5D06F`: the edge of an item that is not sorted yet.
- **Soft white** `#FBF5EE`: the caption box.
- **Ink** `#17131F`: words that have been said.
- **Quiet grey** `#A09AA5`: words that are still to come.

### On-screen type (set in code)

- **Column heading:** Fraunces Black Italic, softest setting, 67 px on the board, 140 px in the opening. Two colours blended from left to right.
- **Board title:** Londrina Solid, 88 px. White capitals. Each letter opens from a thin sliver.
- **Side note:** Londrina Solid, 41 px. Three short lines beside an item, one word at a time.
- **Caption:** Poppins Bold, 50 px. Two to four words in a soft white box, at chest height.

## Shot types

1. **The three words.** The speaker, with the three column names stacked large above them.
2. **Item beside the face.** One item, about a quarter of the frame wide, tilted next to the head.
3. **Sorted, with a note.** The item is small on the board, and a short note says when the rule applies.
4. **The back of the item.** The speaker moves to the other side. The item turns over to show a number.
5. **The full board.** Every item has its place, just before the board turns into shelves.
6. **The three shelves.** No speaker. The columns become shelves with a small label under each item.

## Motion and pacing

The board never moves while the speaker talks. Only the item being discussed does.

- **Three words become a board.** Stack: The three column names sit large above the speaker from the first frame. Spread: They shrink and slide apart into a row in about 0.7 s, one just after the other, with blur. Lines: Two dashed lines draw down between them. Title: Letters open from thin slivers, one every 0.04 s.
- **Pop in, then fly up to a column.** Pop: The item spins in beside the face in about 0.3 s, goes slightly too big, then settles at a tilt. Hold: It waits for about two seconds while it is named. Fly: It shoots up in about 0.6 s, blurred along its path, and straightens as it shrinks. Edge: Its edge changes to the colour of the column it lands in.
- **Turn it over for the number.** Swap sides: The speaker cuts to the left and the item lands on the right. Turn: The item turns over like a card in 0.5 s to show the number on its back. Strike: A red line crosses out the old number in about 0.2 s. Answer: The new number takes its place, then the item turns back and flies up.
- **The row makes room.** Shift: As the new item takes off, the items in its column start moving. Step down: When a row already has three, the last one steps down to a second row. A note takes the space of two items. Timing: All of it takes about half a second, so the space is ready when the item lands.
- **A note, then a change of mind.** Note: The words appear beside the item one at a time, from grey to white, about 0.16 s apart. Fade: The note fades out in 0.25 s. Cross: The item slides over the lines into another column in about 0.8 s. Tidy: The items it left behind close the gap.
- **The board becomes three shelves.** Tilt: The picture tilts up in 0.9 s until the speaker drops out of view. Grow: The headings and items glide down to three long shelves and get twice as big. Labels: A small label appears under each item. Count: The minutes on the labels drop, and the total under the shelves falls with them.
- **Pacing:** a new item every three to nine seconds. It waits beside the face for one to three seconds, then flies.

## Sound

- **Voice:** leads everything. The item takes off as the speaker says the column name.
- **Music:** calm and quiet, 15 dB or more under the voice. `sounds/music.mp3` is ready to use.
- **Sound effects (optional):** one soft tick as an item lands, no more.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Three columns: the item, where it goes, and the one reason why. Say something surprising early, and let one item change column near the end. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Mark on the script where each item pops in, takes off and lands.
3. **Cost check.** Items, board and moves spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot type, made with the kit, with a real frame of the speaker. Include the board when it is full.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Speaker and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Items.** Draw each one in `kit/film.js`, then look at them small, at the size they have on the board.
8. **Times.** Set the pop and take-off of every item from the word times, and the captions from the same list.
9. **Render** with `kit/cap.py`, join with ffmpeg and add the voice and music.
10. **Check** a frame every half second: nothing over the eyes, mouth or hair, no clipped words, every item in the column the speaker said.
11. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do use three columns with one-word names that tell people what to do.
- Do show the column names in the very first frame.
- Do give every item its own strong colour, so it can be told apart when small.
- Do keep the board in the same place while the speaker talks.
- Do say the column name as the item takes off.
- Do let one item change column near the end.
- Don't put more than six items in one column.
- Don't cover the speaker's face or hair with an item.
- Don't move the camera while an item is flying, except in the final move to the shelves.
- Don't write notes longer than four words.
- Don't use another company's logo, or artwork or photos you don't own.
- Don't leave an item beside the face after it has been explained.
- Don't copy the example's items, words or name. Copy the look.

## Style values

```yaml
style: Shelf Sorter
format: 9:16, 1080 x 1920, 25 fps
colour:
  board: { colour: "#18142A", opacity: 97% at the top, clear by y 720px }
  column-1: { from: "#FFD07A", to: "#FF8B6B" }
  column-2: { from: "#F6B4E6", to: "#B9A2FF" }
  column-3: { from: "#6FE3E0", to: "#B6EE7C" }
  unsorted-edge: "#F5D06F"
  caption: { box: "#FBF5EE", said: "#17131F", to-come: "#A09AA5" }
type:
  headings: Fraunces Black Italic, SOFT 100, WONK 0, 67px    # free, Google Fonts
  title-and-notes: Londrina Solid, 88px and 41px             # free, Google Fonts
  captions: Poppins Bold, 50px                               # free, Google Fonts
layout:
  title: { y: 214px }
  columns: { centres: 212px 540px 868px, dashed lines: 376px 704px }
  rows: { first: 402px, second: 519px, three items each }
  item-beside-face: { width: 258px, tilt: 7deg, height: level with the eyes }
  item-on-board: { width: 92px, no tilt }
  caption: { box top: 1440px, radius: 20px }
moves:
  spread: 0.7s
  pop-in: { 0.3s, turns about 60deg, 5% overshoot }
  fly-up: { 0.6s, slow start and end, blurred along its path }
  make-room: 0.5s
  change-column: 0.8s
  turn-over: 0.5s
  note: { one word every 0.16s, grey to white }
  caption-word: { grey to ink in 0.12s, as it is said }
  tilt-to-shelves: 0.9s
speaker: { colours as filmed, head and shoulders, top of hair at about y 730px }
pacing: { one item every 3-9s, item waits 1-3s, total: 30-120s }
sound:
  voice: leads all the way
  music: { quiet, 15dB or more under the voice }
  sfx: none needed
  master: { loudness: -14 LUFS, true-peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/shelf-sorter/) again and compare: every move in your video matches its clip there.
- The three column names can be read in the very first frame.
- Every item can be told apart on a phone when it is small on the board.
- The total at the end is the sum of the labels on the shelves.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every number came from me.
- The final file plays from start to end with sound.
