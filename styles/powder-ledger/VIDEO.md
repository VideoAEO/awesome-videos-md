# Powder Ledger video style

A data story told like a newsroom would tell it. A presenter talks to camera, giant words painted on a pale blue wall act out the point, and plain charcoal charts carry the proof. Crimson always marks the subject of the story, cyan what it is compared with. Scenes change with hard cuts, and inside a chart only the data moves.

## At a glance

| | |
|---|---|
| **Good for** | Research reports, survey results, industry trends and opinion pieces with proof. YouTube videos from 5 to 15 minutes. |
| **Not good for** | Launch films, app demos and stories with no numbers in them. |
| **Best audience** | People who want the evidence: buyers, analysts, press and curious viewers. |
| **Pros** | Makes numbers easy to follow and easy to trust. The charts are drawn from your own table. |
| **Cons** | You need real data with a source, and a speaker or a strong voice. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/powder-ledger
```

Then open and look at every image in `styles/powder-ledger/reference/` and pull a few frames from `styles/powder-ledger/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/powder-ledger/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write what is on screen (presenter, wall word, photo or chart), with the source of every number. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the charts and words timed to it, and soft music only under the opening and the ending (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Wall, words, board and charts | HTML canvas filmed in Chrome, starting from `kit/pl.js` | Required, free |
| The presenter (optional) | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone or webcam, or leave the face out: the wall words and charts carry it |
| Photos and old film (optional) | Public-domain (CC0) pictures, such as Wikimedia Commons | Your own photos |
| Voice | The voice in the presenter footage. For an AI voice, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts Overpass, Source Serif 4 and Montserrat | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The finding in one sentence, and two to five tables of real numbers, each with its source | Presenter footage (1920x1080 or larger), photos (1600 px wide or more), a logo |
| Thought leadership | The opinion in one sentence, and at least one table of real numbers that backs it, with its source | The same as above |

**General vibe:** this style always needs real numbers. Never show made-up figures as if they were real. If I have none, help me find a public dataset first.

**Does not make:** product demo, promo, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up publisher called "The Lantern Desk" in a made-up city. Every number in it is invented. The presenter is a HeyGen digital twin. The photo is public domain.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (32 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for every move | Start from this code. Change the words and the numbers; keep the timing and the layouts |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video. It packs every move into 32 seconds, so it is much faster than a real video.

Copy the look, not the content: use my story, my numbers and my words, not our night buses.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 25 frames a second. For 9:16, put the chart in the upper two thirds and one big number under it.
- **Two worlds.** Talk happens on the powder blue wall or in the presenter's own room. Proof happens on flat charcoal.
- **Presenter.** Full frame, wide or close, or in a tall frame with a white border in front of the wall. Footage exactly as filmed: no colour change, no dark corners, no cut-out.
- **Wall words.** One or two giant words, one shade deeper than the wall, with the plaster showing through.
- **Chart page.** A headline that states the finding, a grey line under it that says what is measured, thin grid lines, the source at the bottom.
- **Colours.** Powder wall `#A7C4F2`: the plaster wall behind the talk. Wall paint `#5F90E6`: giant words, one shade deeper than the wall. Charcoal `#252931`: every chart page. Grid line `#3F444D`: chart rules. Label grey `#9A9CA2`: subtitles, axis numbers. White `#FFFFFF`: chart headlines, tag strips. Crimson `#FF0A54`: the subject of the story. Cyan `#1CC4F4`: what it is compared with. Cream `#F2E5DA`: the rest, in bars. Taupe `#B9AAA0`: totals and background lines. Pink `#FFB9C9`: a second example.

### On-screen type (set in code)

- **Wall words:** Montserrat Black, 260 to 330 px. Capitals, one shade deeper than the wall.
- **Chart headline:** Overpass Medium, 58 px. White, one or two lines, key words in their line's colour.
- **Chart subtitle:** Overpass Regular, 40 px. Grey, says what is measured.
- **Big numbers:** Overpass ExtraBold, 190 px. In the colour of the line they come from.
- **Axis numbers:** Overpass Regular, 34 px. Grey.
- **Strips and tags:** Source Serif 4 Bold, 56 to 84 px. Black on white boxes, second line in small capitals.

## Shot types

1. **Presenter with a tag.** Straight to camera, wide or close, with a white serif tag at shoulder height.
2. **Photo with a headline.** A real black-and-white picture in a 4:3 frame on black, the headline on white strips across it.
3. **Painted wall.** The presenter in front of a powder blue wall with one or two giant words painted on it.
4. **Hanging board.** A chart board drops in beside the presenter, just before the video goes into it.
5. **Small charts side by side.** The same chart for several places, so the pattern repeats.
6. **Number beside a chart.** One big number next to the line it comes from.

## Motion and pacing

- **A tag slides in, then the headline.** Punch-in: A hard cut from wide to close, no zoom. Tag: Two white strips slide in and slow down over about 0.55 s. Cut: Straight to a real photo or old film in a 4:3 frame. Headline: The title sits on strips across the picture (ours are white, the original uses black).
- **Words that act out their meaning.** Late shift: Each line climbs out of its own baseline in about 0.3 s, 0.2 s apart. Packed: Letters push in from the right and squeeze the ones already there (our own word and trick). Wait: The letters drift apart until they run off the wall (ours too). Paint: One shade deeper than the wall, with the plaster showing through.
- **The board becomes the chart.** Drop: In ours, the board falls in on two cords and swings to a stop. Hold: In ours, it hangs still for about a second, so people see it is a chart. Dive: The camera goes into it in about 0.45 s, with heavy blur in the middle. Land: The board fills the frame exactly and its lines keep drawing.
- **A number steps out of a line.** Line: The first line draws in about 1.3 s, slowly at first. Number: Its number appears beside the chart in the same colour. Dim: Everything from the first example drops to about 40%. Second: The crimson line draws, a ring marks the point and the bigger number lands.
- **Grey first, then the two sides.** Context: Grey lines draw first with a dot at the tip, about 1.2 s. Dim: They fade back to about 40%. Two sides: Crimson and cyan draw at the same time, about 1.2 s. Labels: In ours, each name fades in beside its line once it has drawn.
- **Two-part bars that grow at once.** Both parts: Each part grows from its own start, so a gap closes between them. Order: One bar after another, about 0.2 s apart. Ease: About 0.55 s each, fast then slow. Focus: The bars you are not talking about dim (our ending).
- **Cuts:** hard cuts only. The one exception is the dive into the board.
- **Rhythm:** talk and charts take turns. A chart stretch runs 12 to 31 seconds. Say why it matters before the first chart; about 47 seconds in is right for a 13 minute video, sooner for a short one.
- **Presenter:** on screen for a little under half of the video.

## Sound

- **Voice:** leads everything. Start each line or number as it is said.
- **Music (optional):** very soft, under the opening and the ending only, about 20 dB under the voice. None under the charts.
- **Sound effects:** none.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the presenter says, and what is on screen. For each chart, write its headline as a full sentence and name the source. Pick two to four wall words, and say how each one acts out its meaning. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types.
3. **Cost check.** The wall and charts spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit from my real numbers, with a frame of the presenter in place.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Presenter and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Draw.** Build each scene from the closest one in `kit/pl.js`. Start each line, number and wall word on the word it stands for.
8. **Render** each scene with `cap.py`, then join them with ffmpeg and add the voice.
9. **Check** a frame every half second: nothing over the face, no clipped labels, every number matches my table.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do write the chart headline as a full sentence that says the finding.
- Do colour the key words in the headline to match their lines, so you can skip the legend.
- Do keep crimson for the subject of the story, all the way through.
- Do draw the context in grey first, then dim it before the main lines arrive.
- Do make each wall word do what it says.
- Do put the source of the numbers at the bottom of every chart.
- Don't fade or slide between scenes. Cut.
- Don't move the camera inside a chart. Only the data moves.
- Don't use the wall words for whole sentences. One or two words is enough.
- Don't show a chart before people know why they should care.
- Don't cover the presenter's face with a board, a tag or a word.
- Don't copy the example's story, numbers or name. Copy the look.

## Style values

```yaml
style: Powder Ledger
format: 16:9
presenter: { full frame wide and close, or a tall frame with a white border on the wall; footage as filmed }
wall: { colour: "#A7C4F2", soft plaster texture, words: "#2E70E2" at 80% (reads as "#5F90E6") }
chart-page: { bg: "#252931", grid: "#3F444D", labels: "#9A9CA2" }
data: { subject: "#FF0A54", compared-with: "#1CC4F4", rest: "#F2E5DA", totals: "#B9AAA0", second-example: "#FFB9C9" }
strips: { white boxes, black serif, each line its own box, butted together }
type:
  charts: Overpass          # free, Google Fonts
  strips: Source Serif 4    # free, Google Fonts
  wall: Montserrat Black    # free, Google Fonts
  headline: { weight: 500, size: 58px at 1080p, full sentence, key words coloured }
  subtitle: { weight: 400, size: 40px }
  numbers: { weight: 800, size: 190px }
motion:
  cuts: hard cuts only
  tag: { slide in + slow down, 0.55s }
  wall-word: { rise 0.3s per line, hold ~0.5s, leave with a fade, or by acting out the word }
  board-dive: { hold ~1s (our choice), 0.45s, motion blur, lands exactly on the full chart }
  line-draw: { grey 1.2s, dim to 40%, colours 1.2s together, dot at the tip }
  label: { fade in 0.24s, after the line has drawn }
  bars: { 0.55s each, 0.2s apart, both parts grow at once }
pacing: { first chart: ~47s in, chart stretch: 12-31s, presenter share: ~46% }
sound:
  voice: leads
  music: very soft under the opening and the ending, none in the middle
  sfx: none
  master: { loudness: -14 LUFS, peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/powder-ledger/) again and compare: every move in your video matches its clip there.
- Every chart headline is true of the chart under it, and charts agree with each other.
- Every chart names its source, and every figure came from me or that source.
- Crimson is the subject of the story in every chart.
- No board, tag or word covers the face.
- The board fills the frame exactly when the dive ends, with no jump.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
