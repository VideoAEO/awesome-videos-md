# Vermilion Bar video style

A teaching style built on one device: a flat orange-red bar. It holds the key line over the speaker, then marks the words that matter in a real email, page or invoice. Panels wipe to a list, and a numbered card opens each new idea.

## At a glance

| | |
|---|---|
| **Good for** | How-to lessons, common mistakes, and going through a real email, page or document. Videos from 3 to 12 minutes. |
| **Not good for** | Fast promos, brand films and data-heavy stories. |
| **Best audience** | Business viewers who want to learn one practical thing. |
| **Pros** | Simple to make: one bar, one colour, one font. Everything but the face is made with free tools. |
| **Cons** | Leans on a speaker on camera (your own footage or an AI avatar) and a clear voice. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/vermilion-bar
```

Then open and look at every image in `styles/vermilion-bar/reference/` and pull a few frames from `styles/vermilion-bar/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/vermilion-bar/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write what is on screen (a bar, a list, a tip card or a page). Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the bars and pages timed to it, and quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| The presenter | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone or webcam. With no face at all, put the bars on the dark and warm white pages |
| Bars, cards, lists and pages | HTML canvas filmed in Chrome, starting from `kit/vb.js` | Required, free |
| Voice | The voice in the presenter footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the font Kumbh Sans | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic or script, and presenter footage (1920x1080 or larger, or an AI avatar) | A logo, the real email, page or document you want to go through |
| Thought leadership | The idea in one sentence, the mistake it corrects, one real example to take apart, and presenter footage as above | A logo |

**General vibe:** use made-up examples. Never show made-up figures as if they were real ones about my product.

**How much face:** this is a presenter style, so when you ask how much of the video should show the face (stage 1), recommend about 75%, not 20%. If an AI presenter for that long costs too much, use more dark and warm white pages and say what the video loses.

**Does not make:** product demo, promo, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up invoice reminder tool called "Dunnifold". The presenter is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (35 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for every move | Start from this code. Change the words; keep the timing and the layouts |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video. It packs every move into 35 seconds, so it is much busier than a real video.

Copy the look, not the content: use my words and documents, not our reminder, names and invoice.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, keep the bars low and put lists below the face.
- **Presenter.** Full frame, or on one half beside a list. Cut in tighter now and then to change the pace.
- **Footage.** Exactly as filmed: no colour change, no filter, no dark corners.
- **Bars.** Flat, square corners, no shadow, 1.5 times as tall as the type. Low and to one side, never over the face.
- **Dark pages.** Near-black with a faint warm glow in the bottom right, and a thin orange rule beside the text.
- **Warm white pages.** Rows, invoices and documents, with one thing marked.
- **Logo.** A small orange square in one corner, on screen throughout.
- **Colours.** Vermilion `#F4500C`: bars, highlights, bullets. Deep vermilion `#D4320A`: the dark end of the fades. Amber `#F79A2E`: the light end of the fades. Pale peach `#FFCFA3`: the glow in one corner of a tip card. Near-black `#19181A`: lists and long text. Warm white `#FAF8F4`: pages, rows and invoices. Ink `#131214`: words on warm white.

### On-screen type (set in code)

- **Opening word:** Kumbh Sans Bold, 690 px. Ink on warm white, wider than the frame.
- **Bar over the speaker:** Kumbh Sans Bold, 88 px. White; the bar is 1.5 times as tall.
- **Tip card:** Kumbh Sans Bold, 136 px. White on the orange fade.
- **List title:** Kumbh Sans Bold, 74 px. White on near-black.
- **List row:** Kumbh Sans Regular, 62 px. White, square orange bullet.
- **Long text:** Kumbh Sans Regular, 50 px. White on near-black.
- **Phrase lifted out in a bar:** Kumbh Sans Regular, 92 px. White, same weight as the text it came from.
- **Note under a bar:** Kumbh Sans Medium, 48 px. White, one short line.

## Shot types

1. **Speaker with the key line in bars.** One or two bars, low on the left, clear of the face.
2. **Opening title on warm white.** A word too big for the frame, then one bar held by thin guide lines.
3. **Speaker beside a list.** The face keeps half the frame. The list fills the dark half.
4. **Tip card.** A number, a few words and an orange fade. Nothing else.
5. **Long text, taken apart.** The weak phrases pulled out in bars, with a short note under each.
6. **Page with one thing marked.** Rows or a document on warm white, one bar on what matters.

## Motion and pacing

- **The key line types itself into bars.** Grow: A bar stretches out from the left in about 0.3 s, in small steps rather than one smooth slide. Type: The letters fill in just behind the front edge. Second line: The next bar starts about 0.13 s after the first, on the row below. Leave: It runs backwards in about 0.35 s: letters go, then the bar. Closer: The shot cuts in tighter before the next line.
- **A title squeezes down to the speaker.** Drift: A huge word slides slowly behind thin guide lines. Swap: The title is swapped for one bar in the middle. Squeeze: The bar shrinks to a small slot. Open: The slot opens in layers of black, then orange, then the speaker. Name: An orange line runs across low on the right, and a small name tag unrolls under it.
- **Coloured panels wipe to a list.** Wipe: Orange, white and amber panels cross the frame in about 0.65 s. Stagger: Each edge follows the last by less than a tenth of a second. Settle: The speaker is now on the left half, and the right half is near-black. Rows: Each row fades and slides in over about 0.25 s, as it is said. Mark: The last row turns into a bar.
- **A numbered card names the next idea.** Cut: In a full video, a hard cut takes you from the speaker to a full orange fade. Lines: Two thin guide lines and a small white square with the number. Type: The words type in within about half a second. Hold: It stays for 2 to 3 seconds, then the video cuts back to the speaker.
- **A real message, taken apart.** Block: An orange block grows from the left, in steps, until it covers the text area. Reveal: It shrinks back to a thin rule at the side and leaves the message behind. Mark: A highlight sweeps across each weak phrase in about 0.4 s. Lift: Everything else fades and the marked phrases fly up into big bars. Note: A short fix types in under each one.
- **A page whips up over the speaker.** Whip: A warm white page rushes up in about 0.4 s, blurred up and down. Step: An orange frame steps down the rows and stops on the right one. Label: A bar beside it says why. Whip again: The page rushes on to a second document. Mark: One line is highlighted and one bar names the point.
- **Cuts:** hard cuts. Keep the panel wipe and the page whip for moving to a list or a document.
- **Presenter:** on screen for about 75% of the video. A tip card lasts 2 to 3 seconds; a dark page stays until people have read it.

## Sound

- **Voice:** leads everything. Bring in each bar, row or note as it is said.
- **Music (optional):** under the opening title only, then voice alone.
- **Sound effects:** none.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the presenter says, and what is on screen. Mark the key line for each bar, the points that open with a tip card, the text you will take apart, and the fix for each weak phrase. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types.
3. **Cost check.** The graphics spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit, with a frame of the presenter in place.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Presenter and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Draw.** Build each move from the closest page in `kit/`. Start each bar on the first word it shows.
8. **Render** each page with `cap.py`, then join them with ffmpeg and add the voice.
9. **Check** a frame every half second: nothing over the face, no clipped words, no words that move after they land.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do put only the key line in a bar, in the words the speaker is saying.
- Do keep a bar to one or two short lines of about four words each.
- Do show the real thing: the actual email, page or invoice you are talking about.
- Do say what is wrong with a phrase, then give the fix straight under it.
- Do start each new idea with a numbered tip card.
- Do keep bars low and to one side, clear of the face.
- Don't caption every sentence. If everything is in a bar, nothing stands out.
- Don't round the corners or add shadows. The bars are flat and square; only the opening title bar has a colour fade.
- Don't use a second bright colour next to the orange-red.
- Don't mark more than two or three phrases on one page.
- Don't move or shake the words once they have landed.
- Don't add a filter or a vignette to the speaker.
- Don't copy the example's words, names or invoice. Copy the look.

## Style values

```yaml
style: Vermilion Bar
format: 16:9   # all sizes below are at 1920x1080, 30 fps
colours: { bar: "#F4500C", deep: "#D4320A", amber: "#F79A2E", peach: "#FFCFA3", dark: "#19181A", page: "#FAF8F4", ink: "#131214" }
bar:
  shape: flat, square corners, no shadow (the opening title bar fades amber to deep vermilion)
  type: 88px, white
  height: 1.5x the type size
  side padding: 0.24x the type size
  gap between bars: 0.17x the type size
fades:
  tip card: peach in one corner, amber, vermilion, deep vermilion
  dark page: near-black with a faint warm glow in the bottom right
guides: { 1 to 2px lines, light grey on warm white, pale on orange }
mark: { small orange square with your logo, 58px, one corner, on screen throughout }
type:
  all: Kumbh Sans 400 to 700   # free, Google Fonts
motion:
  bar-in: { 0.3s, stepped 15 times a second, width 42% > 74% > 90% > 100% }
  second bar: { starts 0.13s later }
  bar-out: { 0.35s, same steps backwards }
  panel wipe: { 0.65s, edges 0.085s apart, fast start and soft stop }
  list row: { 0.25s fade and slide }
  tip words: { typed in 0.45s, hold 2 to 3s }
  text block: { grows 0.4s, shrinks to a side rule 0.45s, stepped }
  highlight: { 0.4s a phrase, left to right }
  page whip: { 0.4s, blurred up and down only }
sound:
  voice: leads
  music: opening title only
  sound effects: none
  final mix: { loudness: -14 LUFS, peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/vermilion-bar/) again and compare: every move in your video matches its clip there.
- No bar covers the face.
- Every bar starts on the first word it shows.
- Orange-red is the only bright colour, and it only points at things.
- Names and private details in real emails or pages are hidden.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
