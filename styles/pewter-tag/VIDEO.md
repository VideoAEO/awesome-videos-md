# Pewter Tag video style

A vertical short that follows the money. White price tags land over the speaker, then the same tags carry the story on pale grey pages: a marked line in a document, one price that splits into parts, an orange bar chart and a quote that gets an answer. Orange is the only bright colour. Voice led, no music needed.

## At a glance

| | |
|---|---|
| **Good for** | Shorts, Reels and LinkedIn videos of 40 seconds to 2 and a half minutes that explain what something really costs, or where money, time or orders go. |
| **Not good for** | App demos and topics with no numbers. |
| **Best audience** | Buyers and teams who scroll on a phone and trust a clear number. |
| **Pros** | One surprising price carries the whole video. Every page is made in code, so there are no image credits to buy. |
| **Cons** | Needs real numbers with a source, and parts that add up. |

You are building a finished vertical short in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/pewter-tag
```

Then open and look at every image in `styles/pewter-tag/examples/keyframes/` and pull a few frames from `styles/pewter-tag/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/pewter-tag/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content and my numbers, and beside each line write which tag, page or chart is on screen and what lands on it. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the tags, pages and captions timed to it, and quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Tags, pages, charts and captions | HTML canvas filmed in Chrome, starting from `kit/pt.js` | Required, free |
| The speaker | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone. Or leave the speaker out and put the first tags on a pale grey page |
| Voice | The voice in the speaker footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts Libre Franklin, Source Serif 4 and Besley | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Social short | One surprising price or number, the parts it is made of, and where the numbers come from | Footage of a person talking (1080x1920 or larger, or an AI avatar), a document or quote to mark, a set of numbers over time, a logo |

**General vibe:** the tags, charts and quotes must use my real numbers and words, with the source at the bottom of the page. If I only want to see the look, use made-up ones and write "Made-up numbers" on every page.

**How much face:** recommend 25% to 55% for this style. Open and close on the speaker.

**Does not make:** product demo, promo, testimonial, long explainer. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up delivery planner called "Brackenlow". The prices, contract and quote are invented. The speaker is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (42 s, 9:16, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `kit/` | The code for every move | Start from this code. Change the numbers, words and footage; keep the type, timing and layouts |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my numbers and words, and my own mark in the corner, not Brackenlow, its tag mark or its delivery prices.

## Look

- **Frame.** Made for 9:16 at 25 frames a second. For 16:9, put the parts side by side and keep the caption under them.
- **Speaker.** Full frame, exactly as filmed: no colour change, no dark corners. Two crops, 100% and 112%, with hard cuts between them.
- **Bottom of the frame.** Only the small source line goes under the captions. Apps put their buttons there.
- **Colour jobs never change.** Orange means look here. Nothing else is bright.

- **Pewter white** `#F4F4F6`: every page.
- **Tag white** `#FFFFFF`: tags, quote cards, title strips.
- **Ink** `#121212`: most words and numbers.
- **Orange** `#EE6712`: underlines, bars, the route.
- **Pale orange** `#F6C9AA`: the second part of a bar.
- **Marker orange** `#FBA169`: behind a marked phrase.
- **Tag edge** `#C5C5CA`: thin outlines and arrows.
- **Caption grey** `#7E7E84`: strip behind the captions.

### On-screen type (set in code)

- **Tag label:** Libre Franklin Medium, 31 px. Capitals with a little extra space. Says what the number is.
- **Tag number:** Libre Franklin ExtraBold, 50 px. The number, right under the label.
- **Title:** Source Serif 4 ExtraBold, 78 px. Two short lines, each in its own white strip.
- **Page heading:** Libre Franklin ExtraBold, 46 px. Top left of a page. Says what you are looking at.
- **Quote:** Libre Franklin ExtraBold, 60 px. Three short lines, with who said it in Regular at 40 px.
- **Contract:** Besley, 46 px. Regular for the page, SemiBold for the line that matters.
- **Caption:** Libre Franklin Bold, 40 px. One or two short lines in a grey strip, until the end card.

## Shot types

1. **The price tags.** The speaker fills the frame. Tags land in the clear space above the head.
2. **The title.** The camera is a little closer. A serif title types on in white strips.
3. **The document.** A page of the contract, with one phrase marked in orange.
4. **The split.** One price breaks into parts, and an orange route shows where most of it goes.
5. **The count.** Orange bars, with a bracket and a total over the part that matters.
6. **The quote.** A quote on a white card. The key words are marked and a tag answers it.

## Motion and pacing

Things fade in while rising about 35 px, settle softly, then hold still. The page itself never moves or zooms while someone reads.

- **Tags land on the shot.** Land: The tag fades in over 0.45 s and drifts up about 35 px. Underline: An orange line runs under the number in 0.6 s, starting just as the tag turns solid. Compare: Slide the first tag aside so the second can land next to it. You can also swap them, one at a time. Clear: Tags stay off the face. They leave in 0.55 s, still rising.
- **Mark the line, then price it.** Arrive: The page fades in and slides up, slowing to a stop in 1.5 s. Mark: Marker orange sweeps behind the key phrase in about 0.6 s, one line after the other. Fade: The rest of the page fades back, so only that sentence is left. Price: An orange arrow drops to a tag with what the sentence costs.
- **One price splits into parts.** Branch: Two thin grey arrows with round corners draw down in 0.7 s. Fill: Each tag arrives in turn: box, then label, then number, about 0.3 s apart. Split again: Split one part a second time. The parts always add up to the price above. Follow: Orange runs from the top tag down to the biggest part in 1.9 s, and the rest fade back.
- **Count it up.** Wave: The bars grow left to right, each starting 0.13 s after the last. Key: The words in the heading get matching underlines, so no colour key is needed. Bracket: An orange bracket draws in 0.8 s. It covers only the bars that matter. Total: The bracket opens in the middle and the total fades into the gap.
- **Take the orange away.** Tag: A tag lands over the short bars, with one share. Outline: The orange bars get a thin black outline and the pale parts fade back. Drain: The orange empties out in 1 s and leaves dashed outlines. Point: What is left is roughly level all along, and that makes the argument.
- **Mark their words, then answer.** Card: A wide white card fades in and settles in 0.9 s. Mark: Marker orange sweeps the key words, line by line, in 0.75 s. Fade: The other words fade back. Answer: A tag lands on the corner of the card with the reply.
- **Pacing:** cut about once every 4 to 6 seconds. A page can hold for much longer as long as something new lands on it every second or two.

## Sound

- **Voice:** leads everything. Land each tag as its number is said.
- **Music (optional):** 18 dB or more quieter than the voice.
- **Sound effects:** none needed.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Read my numbers first and find the one surprise. Then two columns: what the speaker says, and which tag, page or chart is on screen. Every spoken number must match the screen, and parts must add up to the price above them. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types.
3. **Cost check.** The pages spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit and my real numbers.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Speaker and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Numbers.** Put mine into the tags in each scene of `kit/pt.js`, and into `MON`, `TOT` and `URG` for the chart. Start the scale at zero.
8. **Build** each move from `kit/pt.js`, each caption on its spoken words.
9. **Render** with `kit/cap.py`, join with ffmpeg and add the voice.
10. **Check** a frame every half second: nothing over the face, no tag over a label, no clipped words.
11. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do open on a price that surprises people.
- Do make the parts add up to the price above them.
- Do give each tag one label and one number.
- Do use orange for one thing at a time.
- Do keep tags and titles off the face.
- Do say where the numbers come from at the bottom of the page.
- Don't add a second bright colour.
- Don't move or zoom the page while someone is reading it.
- Don't bring in two tags at the same moment.
- Don't mark more than one phrase on a page.
- Don't use made-up numbers or quotes in a real video.
- Don't change the colours of the speaker footage. Use it as filmed.
- Don't copy the example's words, numbers or name. Copy the look.

## Style values

```yaml
style: Pewter Tag
format: 9:16, 1080 x 1920, 25 fps
colour:
  page: "#F4F4F6"
  tag: { fill: "#FFFFFF", edge: "#C5C5CA", edge-width: 2px, corner: 5px }   # soft shadow over the speaker only
  ink: "#121212"
  orange: "#EE6712"        # underline, bars, route
  pale-orange: "#F6C9AA"   # second part of a bar
  marker: "#FBA169"        # behind a marked phrase
  caption-strip: "#7E7E84"
type:                       # all free, Google Fonts
  tag-label: Libre Franklin Medium 31px, capitals, +2.4px spacing
  tag-number: Libre Franklin ExtraBold 50px
  title: Source Serif 4 ExtraBold 78px
  page-heading: Libre Franklin ExtraBold 46px
  quote: Libre Franklin ExtraBold 60px
  document: Besley 46px
  caption: Libre Franklin Bold 40px
layout:
  side-margin: 90px
  tags-over-speaker: above the head, top edge at 326px
  caption-line: 1488px on pages, 1560px on the speaker
motion:
  tag-in: 0.45s fade, rises 36px, settles in 0.9s
  tag-out: 0.55s fade, keeps rising 30px
  underline: 0.6s, slow-fast-slow
  marker: 0.6s for a line
  arrow: 0.7s
  parts-of-a-tag: box, label, number, 0.3s apart
  bars: 0.6s each, 0.13s apart
  bracket: 0.8s, then opens in 0.4s
  drain: 1s
  page-camera: none
speaker: as filmed, two crops (100% and 112%), hard cuts
sound: voice only, music optional at 18 dB below the voice
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/pewter-tag/) again and compare: every move in your video matches its clip there.
- Every number said matches the screen, the parts add up, and the source is on the page.
- The chart scale starts at zero.
- No tag, title or caption covers the face.
- Orange is the only bright colour, start to end.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
