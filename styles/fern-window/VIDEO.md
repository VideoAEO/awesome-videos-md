# Fern Window video style

A calm explainer on one flat green stage. The presenter sits in a rounded window that narrows whenever an idea needs room, and simple white shapes act out what they say: discs, a tray of tiles, a page that gains coloured lines and tags. Nothing cuts. Everything slides, narrows or grows, and lands softly.

## At a glance

| | |
|---|---|
| **Good for** | Short explainers of one to three minutes: what a term means, how a process works, why a team should care. |
| **Not good for** | Launch films, long tutorials and videos that need to show a lot of real screens. |
| **Best audience** | Busy people at work who want the idea fast: buyers, managers and new customers. |
| **Pros** | Calm, tidy and easy to put in your brand colour. The presenter stays in view while the idea builds beside them. |
| **Cons** | Looks best with a speaker on camera. The shapes are simple, so it needs a clear script. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/fern-window
```

Then open and look at every image in `styles/fern-window/reference/` and pull a few frames from `styles/fern-window/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/fern-window/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write what is on screen (presenter, disc, tray, page, tag or chart), with the source of every number. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, each disc, tag and caption timed to it, and a light beat underneath if I want one (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Stage, discs, page and chart | HTML canvas filmed in Chrome, starting from `kit/fw.js` and `kit/film.html` | Required, free |
| The presenter (optional) | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone or webcam, or leave the face out: the page and discs carry it |
| Voice | The voice in the presenter footage. For an AI voice, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Light beat (optional) | Any free track you may use, such as public-domain (CC0) music from OpenGameArt | Leave it out |
| Assembly | ffmpeg, and the fonts Albert Sans, Instrument Serif and DM Mono | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic in one sentence, and the three to six steps or parts to explain | Presenter footage (1920x1080 or larger, head near the middle), one small set of real numbers with its source, a logo |

**General vibe:** the shapes are drawn in code, so no screenshots are needed. Only show a chart if I give you real numbers with a source.

**Does not make:** product demo, promo, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up company called "Tillimoor" that looks after invoices. Every name and number in it is invented. The presenter is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (32 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for the whole film | Start from this code. Change the words, icons and numbers; keep the timing and the easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video. It packs every move into 32 seconds, so it is much faster than a real video.

Copy the look, not the content: use my story, my numbers and my words, not our invoices.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 25 frames a second. For 9:16, put the window in the lower half and the graphic above it, and shorten the window instead of narrowing it.
- **Stage.** One flat colour from the first frame to the last. Use my brand colour if it is mid-dark and white reads well on it, and make a slightly darker shade for trays and labels.
- **Presenter.** In a rounded window, 60 px from the edge, with the head in the middle at every width. Footage exactly as filmed: no colour change, no cut-out, no frame.
- **White shapes.** Discs with one line icon, tiles in a dark tray, and one page. One flat offset shadow, no blur.
- **Colours.** Fern green `#2F886F`: the stage, always. Deep fern `#26735D`: trays, lanes, label pills. Title fern `#2C7D66`: the title panel. White `#FFFFFF`: discs, tiles, the page. Paper `#F1F4F8`: chart panel. Line grey `#E4E2DE`: text lines on the page. Violet `#B17AE0`: first idea. Blue `#6983CD`: second idea. Orange `#F2613C`: the one to notice. Tan `#DAC1A1`: thin lines, bars and a spare fourth colour. Overlap `#4A3DB5`: where two circles cross. Caption `#252630`: caption strip, 80% solid.

### On-screen type (set in code)

- **Title:** Albert Sans Medium, 104 px. White, sentence case.
- **Topic in the title:** Instrument Serif Italic, 168 px. White, once per video.
- **Captions:** Albert Sans Regular, 46 px. White on a dark strip, one short phrase.
- **Labels:** DM Mono Medium, 36 px. Capitals, 4 px between letters. A bit smaller inside charts and circles.
- **Big number:** Albert Sans SemiBold, 170 px. Dark ink on the chart panel.

## Shot types

1. **Title panel.** A slightly darker panel with a 60 px margin. Sans first, then the topic in big italics.
2. **Full window.** The presenter fills the panel, with green all round and a caption near the bottom.
3. **Narrow window.** The window is about half as wide. White discs appear in the space, one per phrase.
4. **Window and lane.** The graphic next to the presenter can be a tray, a lane or a ring of discs.
5. **The page.** No presenter. A white page sits alone on the green, and tags explain its lines.
6. **Chart panel.** One small chart on a pale panel. In ours, one big number sums it up.

## Motion and pacing

- **The window slides in, then makes room.** Push: The title moves out to the left with the window right behind it, about 0.75 s. Ease: Quick in the middle, then a long soft landing. No bounce. Narrow: The width halves in about 0.75 s. The height stays, and the head stays centred. Discs: Each one grows in about 0.25 s, on the word it stands for. Stairs: The staircase and its thin lines are ours. The original keeps one flat row.
- **A tray covers the plan, then a lane replaces it.** Row: The discs shrink and move up to make space, about 0.5 s. Tray: A dark green tray of white tiles grows underneath in about 0.6 s. Cover: It rides up over the discs and hides them, about 0.4 to 0.5 s. Swap: It fades out in 0.25 s and the next idea arrives in its place. Lane: Our own ending: an invoice travels an S-shaped lane and each stop gets a tick.
- **Two circles meet behind the page.** Leave: The window slides away and the page takes the middle, about 0.75 s. Grow: A circle grows from behind the page in about 0.45 s while the page shrinks to half. Cross: The overlap turns deep blue-violet, and the page sits right on it. Ours: Two circles, one per question, then a tick. The original grows three at once.
- **The lines on the page explain themselves.** Line: A thin tan line leaves the page, about 0.18 s. Bar: A tan bar opens from its centre, about 0.25 to 0.3 s. Tag: A coloured pill grows beside it, about 0.28 s. Match: One line on the page fills with the same colour, about 0.4 s. Both sides: In ours, tags come out left and right.
- **The page turns into a chart.** Fold: The tags close back into the page, about 0.25 s. Widen: In ours, the page itself stretches into the chart panel, about 0.6 s. Bars: In ours, bars rise one after another, 0.2 s apart. Number: In ours, one big number counts down and stops on the last bar. Original: A ring chart fills over about 2 s, with three small bars and no big number.
- **Discs come out from behind the window.** Return: The window slides in over the chart, which shrinks a little as it is covered. Reveal: As the window narrows, big discs come out from behind its edges. Middle: In ours it narrows to the centre, with one day each side. Icon swap: The old icon leaves on the right, the new one comes in from the left, about 0.4 s. Label: A dark green pill underneath stays still.
- **Between scenes:** no cuts and no fades to black. Something slides, narrows or grows into the next scene. Only captions switch in an instant.
- **Rhythm:** face, then face beside graphics, then graphics alone, and round again. A stretch of graphics alone runs 16 to 21 seconds in a two minute video.
- **Presenter:** on screen for about 63% of the video, and for the first 20 seconds.

## Sound

- **Voice:** leads everything. Each disc, tag and caption lands on the word it stands for.
- **Music (optional):** one light beat under the whole video, at least 10 dB under the voice, fading out at the end.
- **Sound effects:** none.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the presenter says, and what is on screen. Use short sentences, so each caption is seven words or fewer. Mark where the window is full, where it narrows and where it leaves. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types, and say how each one moves into the next.
3. **Cost check.** The graphics spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit, with a frame of the presenter in place.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Presenter and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Draw.** Start from `kit/film.html`. Move the times in `T` and `CAP` to the words they stand for.
8. **Film** the page with `cap.py`, then encode with ffmpeg and add the voice and beat.
9. **Check** a frame every half second: nothing over the face, no clipped labels, no empty stage for more than a moment, every number matches mine.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do keep the same green from the first frame to the last.
- Do narrow the window before the graphic arrives, or as it arrives, so it always has space.
- Do bring in one disc, tile or tag for each phrase the presenter says.
- Do keep the head in the middle of the window at every width.
- Do give each accent colour one meaning per scene.
- Do keep captions short. We suggest up to seven words, changed on the phrase.
- Don't hard cut. Slide, narrow or grow instead.
- Don't bounce or overshoot. Everything lands softly.
- Don't put the window at an angle or add a frame, glow or heavy shadow.
- Don't use the italic anywhere except the title.
- Don't fill the space beside the window with more than one idea.
- Don't copy the example's story, numbers or name. Copy the look.

## Style values

```yaml
style: Fern Window
format: 16:9, 1920x1080
stage: { colour: "#2F886F" or one mid-dark brand colour, flat, same all the way through }
window: { margin: 60px, radius: 28px, full: 1800x960, narrow: 870x960, footage as filmed }
shapes: { disc: 164px, big-disc: 300px, tile radius: 40px, page: 430x560 radius 34px, tray: "#26735D" }
shadow: { offset: "8px 9px", colour: "rgba(20,70,55,.16)", blur: 0 }
accents: { first: "#B17AE0", second: "#6983CD", notice: "#F2613C", lines: "#DAC1A1", overlap: "#4A3DB5" }
type:
  title: Albert Sans 500, 104px        # free, Google Fonts
  topic: Instrument Serif Italic, 168px  # free, Google Fonts
  caption: { Albert Sans 400, 46px, strip: "rgba(37,38,48,.8)", height: 80px, radius: 7px }
  label: { DM Mono 500, 36px, capitals, spacing: 4px }  # free, Google Fonts
motion:
  cuts: none between scenes
  ease: cubic-bezier(.62,0,.16,1)
  slide: 0.75s
  narrow: 0.75s
  pop: { 0.25-0.3s, no overshoot }
  tray: { grow 0.6s, cover 0.4-0.5s }
  circles: 0.45s
  tag: { line 0.18s, bar 0.25-0.3s, pill 0.28s, row 0.4s }
  icon-swap: 0.4s
  captions: hard on, hard off
pacing: { opening on the face: ~20s, graphics stretch: 16-21s, presenter share: ~63% }
sound:
  voice: leads
  music: light beat, at least 10 dB under the voice, fades out at the end
  sfx: none
  master: { loudness: -14 LUFS, peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/fern-window/) again and compare: every move in your video matches its clip there.
- The stage colour is the same in the first frame and the last.
- There is no hard cut between scenes.
- The head is in the middle of the window at every width, and no disc, tag or caption covers the face.
- Every disc and tag lands on the word it stands for.
- Every figure came from me or a named source.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
