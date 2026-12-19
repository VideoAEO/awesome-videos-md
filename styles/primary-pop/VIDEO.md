# Primary Pop video style

A loud, cheerful flat-illustration explainer. Every scene is one full-screen field of saturated colour (electric purple, navy, bright blue, sunflower yellow) with chunky white words that type in and sometimes fall apart letter by letter, and flat stickers drawn with thick dark outlines and hard offset shadows: speech bubbles, coins, labels, globes, little app windows. Scenes hard-cut on the beat. It suits a punchy problem-then-solution promo.

> **Credit.** This style is inspired by [Introducing Deel Payroll](https://www.youtube.com/watch?v=VbRpxqVkfDM) by Deel. All credit for the original video goes to them. This file describes the editing style in our own words. It is not a 1:1 copy of that video, and videos made with it won't be either.



## At a glance

| | |
|---|---|
| **Good for** | Problem-then-solution promos and explainers, product launches with a few features, social shorts, thought leadership told with simple icons, 30 to 90 seconds. |
| **Not good for** | Calm or premium brands, testimonials and faces, and deep product demos with many real screens (screens appear only as small flat app windows). |
| **Best audience** | Broad business audiences and social viewers: HR, payroll, finance, operations and SaaS buyers, startups, anyone scrolling LinkedIn or Shorts. |
| **Pros** | Very easy to read and to follow. Hard cuts on the beat keep energy high. All flat shapes and type, so everything can be drawn in code with no image tool and no screenshots. |
| **Cons** | Loud colour can feel too playful for serious or luxury brands. Good flat illustrations take care; simple code shapes look plainer than a real illustrator's. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/primary-pop
```

Then open and look at every image in `styles/primary-pop/reference/` and pull a few frames from `styles/primary-pop/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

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
| The agent | **Claude** (Claude Code, on the strongest model you have) | Required |
| Flat stickers and illustrations | **Code: Python with Pillow** (`kit/pop.py`) for labels, bubbles, coins, app windows and simple icons; or SVG drawn by Claude and rendered in headless Chrome for richer illustrations (a globe, a stack of objects) | Required, free |
| Every word and every scene | **Code**, starting from `kit/pop.py` | Required, free |
| Product screens (promo and demo) | **Your own screenshots**, redrawn as small flat app windows (thick outline, coloured top bar, simplified rows) | Required for promo and product demo |
| Sound effects | The set in `sounds/`: pop, slide, blip, whoosh, tap. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, the Inter font | Free |

Only Claude and the free tools are required. No image tool: flat, outlined shapes in code match this look better than generated images.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, explainer, social short, thought leadership, product demo.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Two to four screenshots of the product (1200 px wide or more), redrawn as flat app windows, a logo, and the real numbers for any figure shown | Brand colours (up to four, they become the colour fields) |
| Product demo | A screenshot of each step (three to six), 1200 px wide or more, and a logo | The click order |
| Explainer | None: flat stickers and type carry it | A logo |
| Social short | None | A logo |
| Thought leadership | None: one idea per colour field, in words and one sticker | A logo |

**General vibe (no screenshots):** explainer, social short and thought leadership need no screenshots: every scene is colour, words and flat stickers drawn in code, and any app window is a generic flat one with made-up rows.

**Does not make:** testimonial (no faces, and the cartoon tone undercuts a real customer's words). Suggest a style from `styles/index.md` that does.

## Reference images

This style was drawn from an inspiration video, which is kept here so you can see the look, motion, pace and sound for yourself. `reference/stills/`, `reference/avoid/` and an example made with this prompt come later.

| Folder | What is in it | How to use it |
|--------|---------------|---------------|
| `examples/preview.mp4` | The inspiration video this style was drawn from (67 seconds, 16:9, 720p, with its own voice, music and sound) | Watch it first, start to end: the beat cuts and the word animations are the style |
| `examples/keyframes/` | Six key frames: a headline on purple, coins and a label on navy, a flowchart on blue, falling stickers on purple, a ring of avatars on yellow, three app windows on blue | Check every still and shot you make against them |
| `reference/inspiration/` | Seventeen frames across the whole video | The target for colours, outline weight, sticker shapes and layouts |
| `reference/frames/` | Five frames with words: a label with coins, a yellow label in a flowchart, a purple banner on a ring, labelled app windows, a chart card | The target for type size and weight and how labels sit on stickers |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

Copy the look, not the content. The inspiration video belongs to another company: never use its logo, wordmark, product name, words, screens, footage, faces, music or sounds in my video, and never use its frames as images in my video.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080, and it crops well: for 9:16 (1080x1920) put the words in the upper half and the sticker group below, words at about 1.3 times the size; for 4:5 (1080x1350), centre everything with a bit more space above and below. Sizes below are for 1920x1080.
- **Colour fields.** Each scene is one flat colour: electric purple `#7E11DE`, navy `#173476`, bright blue `#336FE9` or sunflower yellow `#F2C127`. Consecutive scenes never share a colour. Sometimes a big circle of the next colour wipes across.
- **Stickers.** Flat shapes with a thick dark outline (`#141B3A`, about 4 px) and a hard offset shadow (8 px down and right, no blur): speech bubbles with "?", "!!!" or "...", coins with a currency sign, rectangle labels, flowchart boxes and arrows, a globe with lilac continents `#C9B8F5`, avatar dots in rings, little app windows with three coloured dots in a coloured top bar. Fills are white, yellow, lilac, pale blue `#A7C6D3` or the brand colours.
- **Colour count.** The four fields, white, the dark outline and one or two pale fills. If I said yes to a site's brand, its colours replace the fields; keep four saturated ones that contrast with white words.
- **End.** A purple field with "Learn more" and my URL in yellow; a cursor clicks the URL.
- **No gradients, no blur, no photos, no 3D.** Every shape is flat with an outline and a hard shadow.

### On-screen type (set in code)

- **Font:** a friendly geometric sans, bold (Inter Bold works; Poppins Bold or Plus Jakarta Sans Bold are free and closer). If I said yes to a site's brand and its font is free, use that.
- **Big lines:** about 64 to 90 px Bold white (yellow for the one key word), left-aligned at the left third or centred, one to four words per line, at most two lines.
- **Labels:** about 40 to 54 px Bold in the dark ink, on a yellow or white label with the outline and hard shadow.
- **Arrive:** words type in word by word on the beat; a key word can bounce in letter by letter; a "broken" word's letters drop off the bottom and tip over; a word repeated in a column scrolls past. Never more than about eight words on screen.

## Motion and pacing

- **Hard cuts on the beat.** A new colour field every 1 to 3 seconds (the inspiration's average shot is about 2 seconds). Within a scene, things move constantly.
- **Springs.** Stickers and labels scale in from 0 to 110 to 100 percent in about 0.3 seconds, in a stagger of 0.1 seconds. Lines (flowchart arrows, rings) draw on.
- **Stacks and tumbles.** Problem scenes pile stickers up and let them tumble and rotate (a tower of "?" bubbles falling); solution scenes put things neatly in rows and rings that slowly orbit.
- **App windows** slide up from the bottom and click: a cursor presses a button that turns from blue to yellow, ticks appear down a column.
- **Close:** about 3 seconds of "Learn more" with the URL, the cursor clicking it.
- **How the inspiration is timed** (67 seconds; use it as the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 5 s | The problem headline types in on purple; "broken" falls apart letter by letter |
  | 5 to 7 s | Navy: coins and a person dot linked by lines, a label |
  | 7 to 11 s | Blue: a flowchart builds around "duplicate processes" |
  | 11 to 18 s | Yellow, then purple: bubbles everywhere, a tower of stickers tumbles |
  | 18 to 22 s | Navy: the product name, then "Like, everything." |
  | 22 to 29 s | Yellow: a globe, rings of avatar dots orbit, a banner lands; it shrinks into an app window |
  | 30 to 47 s | Feature beats: one colour and one sticker group per feature, a word column scrolling |
  | 47 to 53 s | Navy: a line chart card with a tooltip |
  | 54 to 64 s | Purple: closing lines, an app window, the cursor runs the task |
  | 64 to 67 s | Learn more and the URL |


## Sound

I could not listen to the inspiration's audio and could not transcribe it. What is below comes from its loudness peaks matched to the frames.

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a warm, clear library voice and tell me which. Get word-level timings with it. Direct it as upbeat, playful and quick, with a smile; land the key word of each line on a cut. About 150 to 165 words a minute.
- **Music:** one bouncy, quirky, upbeat bed with a clear beat, no vocals. Use `sounds/music.ogg` (40 seconds, loopable) unless I ask for a new one. About 14 LU under the voice; cut scenes on its beats.
- **Sound effects:** playful and frequent: a sound on most sticker landings and every colour cut (the inspiration's peaks fall on its beat about every 0.77 seconds). Use the set in `sounds/` (`pop.ogg`, `slide.ogg`, `blip.ogg`, `whoosh.ogg`, `tap.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Pop | A sticker or label springing in | "A short round cartoon pop, bright" |
  | Slide | An app window or banner sliding in | "A quick paper slide, light" |
  | Blip | A question bubble or a key word bouncing in | "A short rising cartoon blip" |
  | Whoosh | A colour wipe, a tumble of stickers | "A fast airy swish" |
  | Tap | A cursor click on a button | "A tiny plastic tap" |

  Put each effect's loudest point exactly on the frame where the thing lands, flips or is clicked.
- **Mix:** voice normalised to about -16 LUFS. Pop about 18 dB under the voice, slide about 20 dB under, blip about 20 dB under, whoosh about 18 dB under, tap about 22 dB under. Then the full mix to -14 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken script at about 155 words a minute in very short lines (two to six words each): the problem in three or four lines, the turn ("meet ..."), one line per feature, the close and the call to action. Keep every fact in the source. Under each line, note the colour field and the sticker. Show it to me as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One scene per line or two: colour field, the words on screen and how they arrive, the stickers and how they move, and the sound. Check no two scenes in a row share a colour. Save it as `storyboard.md`.
3. **Cost check.** Everything is drawn in code; the only cost is the voice. Say so.
4. **Stickers.** Draw each sticker once with `kit/pop.py` (`label()`, `bubble()`, and new shapes in the same outline-and-hard-shadow rule) and redraw my screenshots as small flat app windows. Compare with `reference/`.
5. **Sheet.** Build one frame per scene, put them on one sheet, numbered, with the line under each, and three frames from `reference/inspiration/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings. Snap each cut to the nearest music beat close to the start of its line.
7. **Frames.** Render at 30 fps from `kit/pop.py`. Each scene is its own field; cut hard between them. Stickers spring, words type in on their word timings.
8. **Check frames.** Compare with `examples/keyframes/` and `reference/`. Fix any gradient or blur, any sticker without its outline and hard shadow, two same-colour scenes in a row, and more than eight words on screen.
9. **Sound.** Place the effects from `sounds/` on landings, cuts and clicks, add the music, and mix.
10. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do give every scene one flat colour and cut on the beat.
- Do give every sticker the same thick outline and hard offset shadow.
- Do keep lines short and words big.
- Do let problems tumble and solutions line up.
- Don't use gradients, soft shadows, photos, 3D or thin outlines.
- Don't put two scenes of the same colour back to back.
- Don't copy the inspiration's product name, stickers or wording. Copy the look.

## Checks

Before you call the video done:

- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without the inspiration's logo, names or screens.
- Every scene is one flat colour, and no two in a row match.
- Every sticker has the same outline weight and hard shadow.
- Cuts land on the music's beats.
- Every on-screen word is spelled right, no text is cut off at the video's size, and all of it reads on a phone.
- The voice is clear over the music and the effects for the whole video.
- The final file plays from start to end with sound.
