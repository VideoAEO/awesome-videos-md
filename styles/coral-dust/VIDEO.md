# Coral Dust video style

A soft, quiet launch style for voice and audio products. Everything sits on warm off-white paper with tiny type. A short line arrives low on the left and its full stop becomes a liquid coral-and-green orb. Clouds of coral and grey dots turn and ripple while a transcript lights up word by word beside them. Between the talking parts, orbs split into level bars, set themselves like a mixer, ride a tilted ring, and once the colour floods the whole frame with a fan of white dots before folding back to the product name.

## At a glance

| | |
|---|---|
| **Good for** | Launches and demos of voice, audio, music and AI assistant products, 20 seconds to 2 minutes. |
| **Not good for** | Loud sales videos, screen-heavy tutorials and talking-head videos. |
| **Best audience** | Early users and buyers of premium tools: on a launch post, X, LinkedIn or a home page. |
| **Pros** | Calm and premium with nothing but code: no image or video model. Works with or without a voice. |
| **Cons** | Very quiet: tiny type is hard to read on a phone. Needs a warm, soft brand. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/coral-dust
```

Then open and look at every image in `styles/coral-dust/reference/` and pull a few frames from `styles/coral-dust/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/coral-dust/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Dot clouds, orbs, bars, rings, the wash and every word | **Code: HTML canvas in headless Chrome** (Playwright), starting from `kit/` | Required, free |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Sound effects | None: our example is music only | Optional. With **ElevenLabs** connected you can ask for the soft ones under "Sound" |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings so the transcript lights up in time | No voice: the transcript lights up to the music. Or record the script yourself; Claude gets word timings with Whisper |
| Assembly | ffmpeg, Python with Pillow and NumPy, the Inter font (in `kit/fonts/`) | Free |

No image or video model is needed: everything is drawn in code. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, product demo, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo or mark (SVG, or PNG 1000 px wide or more), one short opening line, and two or three short lines a voice or assistant would say | Brand colours (two warm colours that blend), a web address, one closing line |
| Product demo | The same as a promo, plus the steps or settings to show as bars and sliders (up to nine bars, up to four sliders, each with a short label) | A real voice sample or script |
| Social short | Product name and one line | A logo |

**General vibe:** this style shows no product screens, so it never needs screenshots. Never show made-up figures as if they were real ones about my product.

**Does not make:** screen tutorials, explainers that need charts or screens, thought leadership or testimonial (no faces). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up app called "Wrenfield" that reads blog posts out loud, with a made-up restaurant host, Mara. Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (25 s, 16:9, music only) | Watch it first, start to end. Pull a frame every half second to see how each move builds |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moves caught halfway | The target for the words blurring in, the dot cloud's density, the bar curve, the orbs on their pills, the tilted ring and the fan of dots |
| `kit/` | The code for all six moves | Start from this code. Change the words, colours and name; keep the timing and easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product, my words and my voice lines, not Wrenfield, Mara or the restaurant booking.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 and 4:5, put the dot cloud in the top half and the transcript under it, centre the bars and sliders, and keep 8% margins. Sizes below are for 1920x1080; scale them to the short side.
- **The page.** Warm paper `#F4F2F0` behind everything, almost empty. No texture, no hard edges, no dark scenes. The only time colour fills the frame is the wash, once or twice a film.
- **Orbs.** Round, with a liquid gradient inside that drifts slowly: coral `#E3553A` on top, orange `#F08A55` through the middle, green `#2E8A4E`, then a dark forest fold `#0E3A22` at the bottom. A fine 5% grain on top. Crisp edges, no outline, no halo.
- **Dot clouds.** About 4,000 dots on a sphere or ring, 1.4 to 3.8 px by depth, about 40% coral and the rest warm grey `#8C8784`. Front dots bigger and stronger. They turn about 20 degrees a second.
- **Bars and rings.** Thin bars with the orb gradient and rounded ends. Rings are 1 px pale grey `#C9C3BF` lines.
- **Brand colours.** If I said yes to a site's brand, swap coral and green for its two main colours when they are warm and blend well; otherwise keep coral and green and say why.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Inter (free, Google Fonts, in `kit/fonts/`).
- **Opening line:** Inter weight 450, 22 to 26 px, near black `#1A1A1A`, the last words warm grey. One short sentence, low on the left. Its full stop is a coral dot.
- **Transcript:** Inter weight 450, 24 to 28 px, to the left of the dot cloud. Words still to come are pale grey, the word being said is coral SemiBold, words already said are soft coral `#E8917A`. Notes like [warm] or [short pause] stay warm grey and never light.
- **Product name:** Inter SemiBold, 30 to 36 px, near black, beside a small orb, with one quiet line under it.

## Motion and pacing

- **Words in:** each word sharpens from a 6 px blur and slides 6 px in 0.35 seconds, about 0.11 seconds after the one before. They leave the same way, 0.05 seconds apart.
- **Full stop to orb:** the coral full stop slides to the centre and swells into an orb in 0.55 seconds with a small overshoot.
- **Dot cloud:** loose dust gathers into a sphere in 1.1 seconds. While a word is said the surface ripples and the word lights, about four words a second. On the last line the sphere opens into a soft ring in one second.
- **Bars on a curve:** the orb shrinks to a dot in 0.5 seconds, spills into nine dots along a shallow arc in 0.4 seconds, and the dots rise into bars whose heights follow a travelling wave. Then they drop back and roll into a short row in 0.6 seconds.
- **Mixer:** four white pills slide open from the left, 0.1 seconds apart. Each orb glides to a level, overshoots a little and settles over about 1.4 seconds. The pills fade in 0.4 seconds and the orbs drop into one row.
- **Ring:** two thin ellipses draw in, tilted about 12 degrees. Three orbs ride the ring, a turn every five seconds, larger at the front, then spiral into one big orb in 0.8 seconds with a small pulse.
- **Wash:** the orb swells past the frame edges in one second, softly blurred. Thirteen rays of white dots rise from the bottom edge and pulse with the music. Then the wash folds back into a small orb and the product name fades in beside it.
- **Between scenes:** crossfades of 0.3 to 0.4 seconds, or a match cut on the same orb. Never a hard cut.
- **Pacing:** in a long film, talking stretches of 20 to 45 seconds (dot cloud and transcript) broken by graphic moments of 4 to 6 seconds. Our 25 second example runs all six moves back to back.

## Sound

Our example is music only: one soft, slow electronic track and no sound effects.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed, with word timings so the transcript lights each word as it is said. Tell me which voice you are using when you show the script. With a voice, keep the music about 15 dB quieter than it.
- **Music:** a soft, slow electronic bed with no vocals. Use `sounds/music.ogg` (75 seconds) unless I ask for a new one. Fade it in over 0.6 seconds and out over 1.6 seconds.
- **Sound effects (optional, off by default):** only if I ask. Keep them soft and only in the graphic moments.

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Pop | An orb appearing or splitting | "A very soft round bubble pop, short, warm, no tone" |
  | Swell | The colour flooding the frame | "A soft airy rising swell, one second, no tone" |

- **Mix:** about -16 LUFS, true peak -1.5 dB or lower. The music sits at -3 dB before the whole mix is normalised (`kit/assemble.py`). Measure the result and turn it down if it lands louder.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: one short opening line (under ten words, ending on a full stop), two or three short lines a voice or assistant would say (with notes in brackets like [warm] if useful), up to nine short labels for the bars or four for the sliders if the video shows settings, and one closing line with the name. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per shot: the move, the words, the length, the sound. Save it as `storyboard.md`.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one.
4. **Sheet.** Render one frame per shot with `kit/cap.py <move> <seconds> <dir> <frame>`, number them, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Moves.** Adapt the pages in `kit/`: `line`, `cloud`, `meter`, `slider`, `orbit`, `wash`. Each draws one exact moment with `render(t)`; the words and timings are in arrays at the top. Look at a few stills of each before rendering all of it.
6. **Voice,** if there is one, in one take with word timings. Set the transcript's word times from them and fit the holds.
7. **Render and join** with `cap.py` and `assemble.py` (see `kit/README.md`). Our order: line, cloud, meter, slider, orbit, wash.
8. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do keep the type tiny and the stage almost empty. The calm is the point.
- Do light the word being said in coral, and leave words still to come in pale grey.
- Do let every orb flow inside, coral on top and forest green below.
- Do grow things from a dot and blur them in; nothing should snap.
- Do save the full-frame colour flood for one or two moments.
- Don't use big headlines or blocks of colour behind text.
- Don't draw dot clouds of faces or people. Keep the shapes abstract.
- Don't add a third accent colour. Coral, green and warm grey are enough.
- Don't cut hard between scenes. Every change is a grow, a blur or a fold.
- Don't copy the example's Wrenfield, Mara, restaurant booking or words. Copy the look.

## Style values

```yaml
style: Coral Dust
format: 16:9
stage: { bg: "#F4F2F0", feel: warm paper, almost empty }
colour:
  coral: "#E3553A"          # the spoken word, coral dots, top of each orb
  soft-coral: "#E8917A"     # words already said
  orange: "#F08A55"
  green: "#2E8A4E"
  forest: "#0E3A22"         # the dark fold at the bottom of each orb
  ink: "#1A1A1A"
  grey: "#8C8784"
  pale: "#C9C3BF"           # words still to come, thin rings
orb: { fill: coral top -> orange -> green -> forest, liquid blobs drifting, fine grain 5%, edge: crisp }
type:
  font: Inter               # free, Google Fonts
  line: { weight: 450, size: 22-26px at 1080p, low on the left, one sentence }
  transcript: { weight: 450, size: 24-28px, spoken: 600 coral, said: soft-coral, next: pale, [notes]: grey }
dot-cloud: { dots: 4000, dot: 1.4-3.8px by depth, turn: ~20 deg/s, ripple while speaking, coral share: ~40% }
motion:
  word-in: { blur: 6px to 0, slide: 6px, time: 0.35s, step: 0.11s }
  orb-grow: { time: 0.55s, overshoot: small }
  split: { dots: 5-7, time: 0.35s }
  level-bars: { count: 9, width: 22px, height: up to 280px at 1080p, on a shallow arc, travelling wave }
  orbit: { ring tilt: ~12 deg, one turn: ~5s, front orbs larger, merge: 0.8s }
  wash: { swell: 1s with soft edge, dots: 13 rays from the bottom edge, pulse with the music }
pacing: { talking stretches: 20-45s, graphic breaks: 4-6s, words lit: ~4/s }
sound:
  music: soft slow electronic bed, about 85-100 beats a minute
  effects: none in our example (optional: soft orb pop, airy swell on colour floods, only in graphic breaks)
  loudness target: -16 LUFS, music 15 dB under any voice
voice: optional
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/coral-dust/) again and compare: every move in your video matches its clip there.
- The dot clouds turn smoothly, and no frame repeats or jumps (compare each frame with the one before).
- Settled words don't shake or drift (see "Nothing ever shakes" in `playbook.md`).
- The paper stays warm off-white apart from the wash, and no third accent colour appears.
- The transcript lights each word as it is said (with a voice, check against the word timings).
- The tiny type is still readable at phone size; if not, go up to the top of each size range.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
