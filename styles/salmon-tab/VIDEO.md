# Salmon Tab video style

A friendly how-to with a presenter. The page is almost white, with a salmon heading tab in the top left corner. As the speaker talks, coloured words fill in a worksheet: tables, gaps in a sentence, tick boxes. The face comes back often, and a desk of sticky notes shows where you are.

## At a glance

| | |
|---|---|
| **Good for** | How-to videos with steps, checklists and before-you-start advice. YouTube videos from 6 to 15 minutes. |
| **Not good for** | Product demos with lots of screens, fast promos, serious or luxury brands. |
| **Best audience** | People learning to do something for the first time, on YouTube or a help page. |
| **Pros** | Clear, warm and easy to follow. Free tools only, apart from the optional AI face and voice. |
| **Cons** | Needs a face about a quarter of the time, and a script with real steps in it. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/salmon-tab
```

Then open and look at every image in `styles/salmon-tab/reference/` and pull a few frames from `styles/salmon-tab/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/salmon-tab/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 30% recommended, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content, and beside each line note what the page shows, and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Pages, tables, captions and handwriting | **JavaScript canvas**, filmed frame by frame in Chrome with Playwright, starting from `kit/moves/` | Required, free |
| Presenter | **HeyGen** (your digital twin or a stock presenter) | Your own webcam or phone footage |
| Desk with sticky notes | **Blender** still from `kit/desk.py`. A finished picture is in `kit/moves/desk.jpg` | Already included, or a photo of your own desk from above |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Your own voice from the face footage |
| Fonts | Baloo 2, Nunito Sans, Besley, Architects Daughter. Included in `kit/moves/` | Already included |
| Whip pans and assembly | Python and ffmpeg | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The subject, and the three to six steps or points it is made of | Presenter footage (1920x1080 or larger), a logo |

**General vibe (no product files):** an explainer can use worksheet pages, tables and tick boxes only. Never show made-up results as if my product made them.

**Does not make:** promo, product demo, social short, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up tool called "Pipwick" that sends welcome notes to new customers. Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (36 s, 16:9, silent) | Watch it first, start to end. It squeezes every move together, so a real video is slower |
| `examples/keyframes/` | Eight frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six more moments, caught halfway | The target for the shrinking face, the red loop, the filling table, the flying word, the whip and the writing pen |
| `kit/` | The code for every scene | Start from this code. Change the words, colours and layouts. Keep the type and the timing |

Copy the look, not the content: use my subject and my words, not our welcome-note story.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, stack the table columns and put the face card above the page.
- **Page.** Almost white, `#FCFCFC`, mostly empty, one idea each.
- **Heading tab.** Salmon `#F0645F`, white words, corners 18 px, a soft shadow below. Always top left. If I have a brand colour, use it here.
- **Four marker colours.** Teal `#2FBFA6`, pink `#EE57CF`, yellow `#DFB20C`, blue `#1899EE`. Each has one meaning for the whole video (ours: ask, feel, send, everything else). Pale tints of them fill pills and ticked cards: `#A9E8DB`, `#FAB6EE`, `#FCEB93`, `#BFE3FB`.
- **Table.** Black lines 7 px, corners 30 px, coloured headings, sky blue `#CBEBFC` labels, one pill in each cell.
- **Paper stage.** Sky blue behind, a white paper about 83% wide, and an upright face card about 20% wide over its left edge.
- **Desk.** Warm wood seen from above, sticky notes in the marker colours, black marker handwriting.
- **Black page.** Pure black, two small lines of book type, only the key words red `#D8130F`. Use it rarely.
- **Presenter.** Use the footage exactly as filmed. Never cover the face. Words go over the chest.
- **Pen red.** `#E3231B` for hand-drawn loops.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

Sizes at 1080p.

- **Words over the face:** Nunito Sans Black, about 190 px, white capitals, soft shadow.
- **Heading tab:** Nunito Sans ExtraBold, about 87 px, white.
- **Worksheet words:** Baloo 2 ExtraBold, 66 to 138 px, black capitals, key words in colour.
- **Pills and cells:** Baloo 2 ExtraBold, about 40 px.
- **Typed line:** Besley Regular, about 70 px.
- **Handwriting:** Architects Daughter, about 55 px.

## Motion and pacing

Things on a page do not bounce or slide in. They fade in where they stand, in about 0.4 seconds, on the word that names them. The one exception is the word bank.

- **Big words, one step closer.** A short phrase lands over the chest, word by word, 0.2 to 0.3 s apart. The shot cuts about 8% closer with each new phrase. Then a hard cut: the face is a small card on a white page. A phrase stays for 0.8 to 2 s, as long as the thought lasts.
- **The face steps aside.** The full-frame face shrinks to an upright card in about 0.45 s, corners rounding as it goes. The card lands half on the paper, half on the blue stage. Big coloured numbers fade in one by one, next to the thing they count (our own twist). A red loop and a yellow tag point at the problem.
- **A table fills in.** The empty table fades in first, in about 0.4 s. Each pill fades in where it stands, in about 0.35 s. Our version fills one whole column at a time. A red loop is drawn round the row that matters, in about 0.5 s.
- **Words fill the gaps.** The sentence comes in with its gaps empty. The missing words wait below in pale chips (our own twist). Each word crosses to its gap in about 0.45 s, when you explain it (our own twist). It turns from black to its colour as it lands on the line.
- **Boxes tick, then the page whips away.** Empty cards and coloured boxes fade in together. A tick is drawn in about 0.2 s and pokes out of its box. The ticked card takes a pale tint of its own colour (our own twist). The page rushes off to the left with a sideways blur, in about 0.4 s.
- **Notes get written on a desk.** Coloured notes wait on a warm wooden desk, seen from above. The marker writes each note while you read it out. The desk comes back at the start of every chapter with one more note filled. Our clip is shortened, so it fills them in one go. At the end all the notes are filled.
- **Typed line.** About 13 to 24 letters a second.
- **Pacing.** The kind of scene changes about every 7 seconds, and something new appears every second or two. About 60% white pages, 28% face, 6% desk.

## Sound

- **Voice:** leads all the way through. Bright and friendly.
- **Music:** a soft bed, about 14 dB under the voice. This folder ships no music, and our example is silent. Ask me for a track, or find a public-domain (CC0) one and show me the source.
- **Sound effects:** a whoosh on a whip, a tick on a tick box, a soft pop when a card lands. All quiet.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Write one title, the three to six steps, and the spoken script. Beside each line, note the scene and which word or pill appears on which spoken word. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Colours.** Give each marker colour one meaning and write the list down.
3. **Cost check.** The pages cost nothing. If I want an AI face or voice, tell me the HeyGen and ElevenLabs cost first.
4. **Sheet.** Film one frame per scene with `kit/moves/cap.py`, number them, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Voice and face.** Make or take in the voice, get the word timings, then make the face footage from the same audio, so the lips match.
6. **Build** the scenes from the pages in `kit/moves/`. Each scene is one function of time. Move the fade times to the word timings.
7. **Film** each scene with `cap.py`.
8. **Join and mix** with `kit/assemble.py` as the starting point. It makes a silent film with the whip pans; add the voice, music and effects with ffmpeg.
9. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do give each colour one meaning and keep it for the whole video.
- Do bring in each word or pill as you say it, not before.
- Do leave the empty version up for a second: empty table, empty box, empty gap.
- Do keep the heading tab in the same corner on every titled page of a chapter.
- Do go back to the sticky notes at every new chapter, so people know where they are.
- Do cut the face closer when the point gets sharper.
- Don't bounce or slide things onto the page. They fade in where they stand. Only the word bank moves.
- Don't colour whole sentences. Colour the one or two words that matter.
- Don't put more than one idea on a page.
- Don't use the black page often. It is for the one line you want remembered.
- Don't cover the face with words. They go over the chest.
- Don't use the salmon for anything except headings.
- Don't copy the example's words, name or welcome-note story. Copy the look.

## Style values

```yaml
# Style values for Claude to follow. You don't need to edit these.
style: Salmon Tab
format: 16:9   # all sizes below are at 1920x1080
page: { bg: "#FCFCFC", mostly empty, one idea each }
tab: { place: top left, bg: "#F0645F", radius: 18px, height: ~130px, soft shadow below }
colour roles: { teal "#2FBFA6", pink "#EE57CF", yellow "#DFB20C", blue "#1899EE" }   # one meaning each
tints: { teal "#A9E8DB", pink "#FAB6EE", yellow "#FCEB93", blue "#BFE3FB" }   # pills and ticked cards
table: { lines: "#0B0B0C" 7px, radius 30px, label cells "#CBEBFC", headings in the role colours }
presenter: { full frame ~28% of the time, steps ~8% closer per phrase; footage as filmed }
paper stage: { bg: "#CBEBFC", white paper 83% wide, upright face card 20% wide over its edge }
desk: { warm wood from above, sticky notes in the role colours, marker handwriting }
black page: { bg: "#000000", type ~70px, key words "#D8130F" }
type:
  worksheet: { font: Baloo 2, weight: 800, capitals }
  tab and captions: { font: Nunito Sans, weight: 800 to 900, capitals }
  typed line: { font: Besley, weight: 400 }
  handwriting: { font: Architects Daughter }
  # all free, Google Fonts
motion:
  fade-in: { time: 0.4s, no movement }
  face-shrink: { time: 0.45s, ease-in-out }
  tick: 0.2s
  red-loop: { time: 0.5s, 9px line, "#E3231B" }
  whip: { time: 0.4s, slide left with sideways blur }
  typing: about 13 to 24 letters a second
  cuts: hard cuts into the face, whip or cut into pages
sound:
  voice: leads
  music: soft bed, ~14 dB under the voice
  sfx: whoosh on whips, tick on boxes, soft pop on cards, all quiet
  master: { loudness: -14 LUFS, peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/salmon-tab/) again and compare: every move in your video matches its clip there.
- Every word, pill and tick appears on the word that names it.
- Each colour keeps one meaning from start to end.
- No word or card covers the face, and the lips match the voice.
- Nothing on a page moves once it has landed.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every claim about my product came from me.
- The final file plays from start to end with sound.
