# Spectrum Edge video style

A short, sleek teaser made only of light on a near-black stage. A band of prism light (teal, lime, amber, coral, or the brand's own colours) runs round the edge of one rounded search or prompt field and spills a soft halo onto the black; the feature name lights up as neon outline type; the camera swoops past a tilted, out-of-focus close-up of a button; a dark answer page tilts in and streams its answer; a burst of light streaks sweeps across; and a glowing pill carries the last line before shrinking to a dot that opens into the logo. Every change lands on the music's pulse. It suits a 10 to 20 second teaser for an AI, search or assistant feature.

## At a glance

| | |
|---|---|
| **Good for** | Teasers and short promos (10 to 20 seconds) for AI, search or assistant features; social shorts; the opening of a longer launch. |
| **Not good for** | Long videos, product demos with many steps, thought leadership, testimonials, light-mode products. |
| **Best audience** | Tech audiences and product users on social feeds: developers, marketers, early adopters. |
| **Pros** | Instantly reads as "new AI feature". The light band is drawn in code, so it is cheap and exact. Very short, so it is quick to make. |
| **Cons** | Too short for detail: one idea only. The glow must be tuned so it does not band or bloom into mush after compression. Rendering many blurred glow frames in Python is slow (a few minutes for 15 seconds). Easy to look generic without a clear, fixed colour order. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/spectrum-edge
```

Then open the key frames in `styles/spectrum-edge/examples/keyframes/` and the frames in `styles/spectrum-edge/reference/frames/`, and pull a few frames from `styles/spectrum-edge/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/spectrum-edge/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|---|---|---|
| The agent | **Claude** (Claude Code, on the strongest model you have) | Required |
| Stage, light band, neon type, swoops, streaks, every word | **Code: Python with Pillow and NumPy** from `kit/spectrum.py` | Required, free |
| Answer page | **Code: HTML and CSS in headless Chrome** (Playwright) from `kit/answer.html` and `kit/render_answer.py`, with its own 3D tilt and streaming | `answer_page_py()` in `kit/spectrum.py`: a plainer page drawn in Python |
| Sound effects | The set in `sounds/`: shimmer, whoosh, rise, click. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or any text-to-speech. Claude gets word timings with Whisper |
| Mix and assembly | ffmpeg and `kit/mix.py`, the Inter font | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo (teaser), social short.

| Type | Required assets (how many, what size) | Optional assets |
|---|---|---|
| Promo (teaser) | A logo (SVG or transparent PNG); the feature name; one example question and a screenshot of its answer (1600 px wide+), dark mode if the product has one | Brand colours for the light band (two to four, in order); without them the Prism palette is used |
| Social short | None in the general vibe: the question and a short answer as text | Logo |

**General vibe (no screenshots):** a social short can use a generic, unbranded dark answer page drawn in code. A promo always needs my real answer screen, redrawn dark.

**Presenter:** none. This style has no face, so skip the face question in stage 1; HeyGen is not used.

**Does not make:** product demo, explainer and thought leadership (it is built for one idea in 15 seconds) or testimonial (no faces). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style (rebuilt in code with our own words and a made-up product, Orrin, with the feature "Deep Ask"). Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (17 s, 16:9, with the style's music and no effects) | Watch it first, start to end. Pull a frame every half second to see how the band runs, the ring closes and the camera moves |
| `examples/keyframes/` | Six frames from it, one per move: `01` streaks flattening into the closing pill, `02` the field with the full ring and the question, `03` the tilted answer panel, `04` the swoop close-up on the chips, `05` the neon name, `06` the logo lockup | Check every frame you make against them for layout, scale and how full the frame is |
| `reference/frames/` | Eight frames drawn by the kit in the Prism palette: the word, the neon name, the swoop, the running band, the full ring with the question, the answer page, the streaks, the closing pill | The target for colour |
| `kit/` | Working code for every piece (see `kit/README.md`) | Start every frame from it |

The video in `examples/preview.mp4` is the source of truth for the look and motion; `reference/frames/` is the source of truth for colour. Where a key frame and the video differ, go by the video. The timings in "Motion and pacing" below are the pacing model.

Copy the look, not the content: the example's words and names are made up. Never show another company's product, logo or screens unless they are mine to show.

## Look

The whole style is light on black: every colour on screen comes from light (a band, a glow, a streak, lit letters), never from filled shapes or pictures. Its signature is the **prism band**: a short run of four colours that travels round the edge of one rounded field and spills a soft halo onto the black around it.

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 (1080x1920): the field is about 90 percent of the width, a little above the middle; the neon name breaks onto two lines; the answer page fills the width with a smaller tilt (about 6 degrees); streaks run more steeply (about 35 degrees). For 4:5 (1080x1350): the 16:9 layouts with the field at about 88 percent of the width and more black above and below. Sizes below are for 1920x1080; scale them with the short side.
- **Palette ("Prism").** Teal `#19E3C2`, lime `#B6F24A`, amber `#FFB238`, coral `#FF5C6C`, always in that order along a band, a gradient or a streak. If I said yes to a site's brand, use its main colours instead (two to four, in their own order), but keep the rule: colour only as light. Never swap in a set of four flat primaries (blue, red, yellow, green): that reads as one well-known search brand.
- **Stage.** Near-black `#0A0A0A`, flat, with fine noise (about 1 level) so glows do not band. No vignette, no texture, no pictures. Most of every frame is empty black; the lit thing takes up 15 to 40 percent of it.
- **The field (the hero).** One rounded search or prompt field, pure black inside, a hairline resting edge `#26282C`, corner radius about 40 px (a full pill when it is one line high). It is about 980 x 150 px when centred and grows taller as text fills it (to about 1500 x 210 px for three lines). A palette icon or send button may sit at its right end, small.
- **The prism band.** A bright line about 4 px thick round the field's edge: either a *running band* (about 55 percent of the edge lit, brightest at its head, fading behind it) or a *full ring* (all of the edge lit, the colours slowly sliding along it). Its halo spills 30 to 70 px outward and is strongest just outside the edge. Inside the field stays black: the light never washes over the words.
- **Neon type.** The feature name in outline letters: Inter Display Medium, about 170 px, 3 px stroke, filled black, the stroke coloured by a left-to-right palette gradient with a tight glow and a wider soft one. Letters light up one after another.
- **Close-ups.** The field's button or a pill seen very close: the plane turned about 25 to 30 degrees, rolled about 14 degrees, two to three times its real size, the near end sharp and the far end soft (depth blur 2 to 8 px), its rim lit by the band. Icons (search, microphone, camera) are white line icons, blurred where they pass the lens.
- **Answer page.** A dark page `#101116` about 1500 px wide, tilted back about 8 to 14 degrees and turned about 8 degrees so its top edge runs uphill; a 3 px palette line glows along its top edge. On it: a row of small tabs, the question at 44 px in light `#EDEDF0`, grey status lines `#8A8C96` that tick through ("Starting 3 searches", "Reading 9 sources"), then the answer streaming in at 26 px with one phrase lit in a lime-to-amber gradient, and a column of dim cards on the right that fill with picture tiles at the end. The camera starts close on the question (it fills the frame at about 60 px) and pulls back as the page settles.
- **Streaks.** Four to six long thin lines of light (2 to 4 px, 600 to 1300 px long), each a palette gradient with a bright head and a fading tail, sweeping across the black at about -18 degrees. They come in a burst, all within half a second, and leave nothing behind.
- **End.** A one-line pill field (about 760 x 90 px) with a full ring of light and the closing line in white Inter Medium 40 px; the pill then shrinks sideways to a dot, the dot glows and changes colour, and opens into my logo mark at about 64 px, alone in the middle of the black.
- **Words are never drawn by an image model.** Every word is set in code.

### On-screen type (set in code)

- **Font:** Inter and Inter Display (free, Google Fonts). If I said yes to a site's brand and its font is a free sans, use it.
- **Sizes (1920x1080):** opening word 150 px Medium white; neon name 170 px outline; text in the field 30 px Regular; answer question 44 px, answer text 26 px, status lines 22 px; closing line 40 px Medium.
- **How words arrive:** words never pop in. They fade in left to right with a soft leading edge tinted in the first palette colour that settles to white behind it (`reveal_text()` in the kit). Text typed into the field arrives fast, a few words at a time (about 30 characters every quarter second), never letter by letter with a caret.
- **How many words:** one or two words on the opening cards; the question up to 25 words over three lines; the closing line 3 to 6 words.

## Motion and pacing

- **One continuous move.** No hard cuts. The camera is always travelling: it swoops past close-ups, pulls back from one thing to reveal the next, and hands over between beats with a dissolve to black, a swoop or a burst of streaks. A new beat lands about once a second, on the beat of the music.
- **Locked to the beat.** The style's music is about 120 beats a minute, a soft accent every half second, and every change on screen lands on one: the neon name lights on a beat, the swoop starts on the next, the field arrives on the next. Plan beats in half seconds.
- **The light band** runs once round the field every 1.8 seconds while it is a running band; as text fills the field it becomes a full ring and its colours slide slowly along it (one palette cycle about every 8 seconds). It fades out over half a second when the field leaves.
- **How it is timed** (15 seconds, no voice; the pacing model for a teaser):

  | Time | What happens |
  |---|---|
  | 0 to 0.8 s | One white word ("Meet") fades in left to right on black |
  | 0.8 to 1.8 s | The feature name as neon outline type, letters lighting one by one in the palette colours (about 0.04 s apart), then settling to one colour while the camera pushes in about 20 percent |
  | 1.8 to 2.8 s | A swoop past a tilted, out-of-focus close-up of the feature button, its rim lit by the band |
  | 2.8 to 3.8 s | The camera pulls back along the field past blurred icons; the logo and the whole field come into view |
  | 3.8 to 4.7 s | The field centred, a running band laps it; it grows taller with "Ask anything" in grey |
  | 4.7 to 5.8 s | A long question (about 25 words) fills three lines, a few words at a time; the band becomes a full ring |
  | 5.8 to 7.6 s | Hold on the full question with the ring of light, then it dims to black |
  | 7.6 to 10.3 s | The answer page: close on the question, pull back as the page tilts in; status lines tick, the answer streams, picture tiles fill the side |
  | 10.3 to 10.8 s | Light streaks burst across the black and straighten into the closing pill's top and bottom edges |
  | 10.8 to 12.3 s | A pill with the closing line, a full ring of light |
  | 12.3 to 12.8 s | The pill shrinks to a glowing dot |
  | 12.8 to 15 s | The dot opens into the logo mark and holds |

- **Swoops:** ease in and out over about one second; motion blur of 6 to 10 px only on the fastest part; the plane turns 10 to 15 degrees during the move; depth blur eases from soft to sharp as it settles.
- **The answer** streams at about 12 words a second, after the status lines (one every 0.35 s). The camera keeps drifting during it (about 3 percent).
- **Length and pace with a voice:** about 1 beat (1 to 2 seconds) per short spoken line, at about 150 to 160 words a minute, so 30 to 40 words for a 15 second teaser. Without a voice (as in the example), the on-screen words and the music carry it.

## Sound

The style has no voice-over: its whole soundtrack is an upbeat sung pop track at about 120 beats a minute, whose accents fall every half second, with the edit cut to them. Its loudness is -15 LUFS with a true peak of -0.9 dB and very little range (2.4 LU), so it sounds full and steady. Videos made with this style can have a voice-over or none; ask in stage 1 if I did not say.

- **Voice (when there is one):** one take for the whole script (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear library voice and tell me which. Get word-level timings with it. Direct it as bright and inviting, quick, one short line per beat.
- **Music:** one bright, bouncy electronic bed with a steady pulse, no vocals. Use `sounds/music.ogg` unless I ask for a new one, and start every beat of the edit on its pulse. With a voice: about 12 LU under the voice. Without a voice: the music is the lead, peaking about 6 dB under full scale.
- **Sound effects:** few and small, on the light and camera moments, or none (our example uses only the music, which also works). Use the set in `sounds/` (`shimmer.ogg`, `whoosh.ogg`, `rise.ogg`, `click.ogg`):

  | Sound | Where it lands (loudest point on this frame) | Prompt (only for custom sounds with ElevenLabs) |
  |---|---|---|
  | Shimmer | The neon name's first letter lighting; the band starting its first lap | "A short bright glassy shimmer" |
  | Whoosh | The fastest frame of a swoop; the middle of the streak burst | "A fast smooth whoosh, under half a second" |
  | Rise | The answer page arriving (ends as it settles); the closing pill's ring lighting | "A short soft rising synth swell" |
  | Click | The question sent; the dot opening into the logo | "A tiny soft click" |

  About one effect per beat change, never two on the same frame, six to nine in a 15 second teaser. Text arriving gets no sound.
- **Mix with a voice** (`kit/mix.py` does this): voice normalised to about -16 LUFS; music about 12 LU under it; effect peaks under the voice's peak by: shimmer 20 dB, whoosh 16 dB, rise 18 dB, click 22 dB. Then the full mix to -14 LUFS with a true peak of -1.5 dB.
- **Mix without a voice:** music peaking at -6 dBFS; effect peaks under the music's peak by: shimmer 12 dB, whoosh 10 dB, rise 12 dB, click 16 dB; then -14 LUFS, true peak -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** For a teaser: an opening word, the feature name, one example question, what happens, one closing line (the call to action). With a voice, about 150 to 160 words a minute, at most 40 words for 15 seconds; without one, at most 12 on-screen words outside the question and the answer. Keep every fact in the source. Under each line, note in a few words which beat shows it (word, neon name, swoop, field, answer page, streaks, pill, logo). Show me the script as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Beat list.** Plan the video in half-second beats on the music's pulse (`sounds/music.ogg`). Give each beat: the voice line (if any), what is on screen, how it hands over to the next (swoop, pull back, dissolve, streaks), and the sound and the exact frame it lands on. Save it as `storyboard.md`.
3. **Cost check.** All code. With my own voice or no voice it costs nothing beyond Claude; with ElevenLabs, a few hundred characters. Tell me the total before spending anything.
4. **Palette and pieces.** Set `PRISM` in `kit/spectrum.py` (and `colours` in `kit/answer.html`) to the palette: the Prism default, or my brand's two to four colours. Put my question, status lines and answer into `DATA` in `kit/answer.html`, with the one phrase to light in `[[ ]]`.
5. **Sheet.** Draw one still per beat at the video's size with the kit (`stage`, `band`, `field`, `neon_text`, `reveal_text`, `tilt`, `streaks`, `orb`, and a frame from `render_answer.py`). Put them on one numbered sheet with the voice line and the sound under each, and two frames from `reference/frames/` beside them for colour. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings (or none, if I chose no voice). If I recorded it myself or used another tool, get the word timings with Whisper. Move each beat to the nearest music pulse to its line.
7. **Answer page.** `python3 kit/render_answer.py answer_frames/ <seconds> 30` renders the page as transparent PNGs with its own tilt and streaming. Needs Playwright and Chrome (see `tools.md`).
8. **Frames.** Render every frame at 30 fps from the kit, following `demo()` in `kit/spectrum.py` as the pattern: one block per beat, each driven by its own 0 to 1 progress. Composite the answer frames with `over()`. `python3 kit/spectrum.py demo out/` renders the kit's own 10 second run of every move, if you want to see one first.
9. **Check frames.** Before the full render, render single frames at the busiest moments and compare them with `reference/frames/` (colour) and `examples/keyframes/` (layout and scale). Fix any banding in a glow (more noise in `stage()`), a halo that spills over the words, a swoop that cuts instead of moving, or text that pops instead of fading in.
10. **Sound.** Write the cue times into a `cues.json` and run `python3 kit/mix.py cues.json mix.wav [voice.wav]`. It lands each effect's loudest point on its cue and sets the levels from "Sound".
11. **Deliver.** One MP4 at the size I chose in stage 1 (1920x1080, 1080x1920 or 1080x1350), 30 fps, H.264 (CRF 16 or better, so the glows don't band), AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep the stage black and put colour only in light: the band, the halo, the neon stroke, the streaks, one lit phrase.
- Do keep the palette in the same order everywhere in one video, and use the Prism palette unless I said yes to my brand's colours.
- Do keep one field as the hero; it grows, laps and rings, but there is only ever one.
- Do keep the camera moving and land every change on a music pulse.
- Do fade words in left to right with the tinted leading edge.
- Do keep it short and about one idea: a feature, a question, an answer, a closing line.
- Don't use four flat primaries (blue, red, yellow, green) for the band: that reads as one well-known search brand.
- Don't use a light background, filled colour shapes, gradients across the stage, photos or illustrations.
- Don't let a halo spill over words, or light wash over the inside of the field.
- Don't add a second field, a second answer page, or more than one burst of streaks.
- Don't cut hard between beats, or hold a still frame with only a slow zoom.
- Don't type letter by letter with a caret, or pop words in.
- Don't copy another company's logo, colours, wording, screens or product. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/spectrum-edge/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video look like the same series as `reference/frames/` (black stage, Prism or my brand colours only as light) and match `examples/keyframes/` for layout and scale, without another company's logo, colours, names, screens or wording.
- The band never shows four flat primaries, and its colours are in the same order every time.
- The glow has no visible banding in the final MP4 (look at the darkest part of each halo).
- No halo covers a word; the inside of every field stays black.
- Every change on screen lands on a music pulse (check five at random against the waveform), and no two effects land on the same frame.
- The video is 20 seconds or less unless I asked for longer.
- Every on-screen word is spelled right, and every line has fully arrived before the shot moves on.
- No text is cut off at the video's size, and all of it reads on a phone (nothing under 22 px at 1080 p).
- The voice (if any) is clear over the music and the effects for the whole video; the mix is -14 LUFS with a true peak of -1.5 dB.
- The final file plays from start to end with sound.
