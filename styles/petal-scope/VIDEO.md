# Petal Scope video style

Tiny natural things seen through a kaleidoscope. It opens on a round microscope eyepiece with petals and pollen folded into a slowly turning pattern. Thin white serif lines appear as many mirrored copies and gather into one, lift off their own reflection, or lock together from small pieces. In one fast run the picture changes on every half beat while the words hold still. A ring of 3D pollen opens round the title, and at the end the name folds into a six-petal mark and the lens closes.

## At a glance

| | |
|---|---|
| **Good for** | Short launches and teasers, 15 to 40 seconds, for research tools, science brands, AI models and ideas about finding patterns. |
| **Not good for** | Tutorials, product demos, talking-head videos. |
| **Best audience** | Researchers, technical buyers and press, on a launch post, X, LinkedIn or a home page. |
| **Pros** | Rich and hard to look away from, with very little text. Free tools only. |
| **Cons** | Can't show a product screen. New specimens have to be modelled or photographed. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/petal-scope
```

Then open and look at every image in `styles/petal-scope/reference/` and pull a few frames from `styles/petal-scope/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/petal-scope/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the font, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full script from my content and show it to me as text: the words on screen for each scene, and the voice lines if I want a voice. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with on-screen words, music and the voice if there is one, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6**: it models the specimens in 3D, and the look depends on them) | Required |
| Specimen pictures and the pollen title | **Blender** through its Python module (`pip install bpy`), starting from `kit/specimens/`. Eight finished pictures are in `kit/tex/` | Required, free |
| Mirrors, words and the lens | Headless Chrome with Playwright, starting from `kit/ps.js` | Required, free |
| Your own close-up photos | Sharp macro or microscope photos you have the rights to, 1300 px or larger | The pictures in `kit/tex/` |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have |
| Assembly | ffmpeg, the Source Serif 4 font (in `kit/fonts/`) | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, thought leadership, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name and a logo or mark (SVG, or PNG 1000 px wide or more) | Three to eight close-up photos that belong to your subject (1300 px or larger) |
| Thought leadership | The idea in one sentence | A logo, close-up photos |
| Social short | None | A logo |

**General vibe:** every type can use the eight pictures in the kit. Never show made-up figures as if they were real ones about my product.

**Does not make:** product demo, explainer, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up field notes app for lab teams called "Fennow". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (21 s, 16:9, with music) | Watch it first, start to end. Pull a frame every tenth of a second through each change |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six changes caught halfway | The target for each mirror move |
| `kit/` | The code for every scene, and the specimen pictures | Start from this code. Change the pictures, the words and the mark; keep the mirrors and the timing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my words, my name and pictures that fit my subject.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. The example is 1280x720; the kit films any size with `SIZE=1920x1080` or `SIZE=1080x1920`, and text and pattern scale with it. For 9:16, split lines into two or three short rows and render the pollen title again at that size with a taller ring.
- **Specimens.** Real-looking close-ups of small natural things: petals, feathers, pollen, an anemone, a shell, a leaf, embers, mushroom caps. Each one needs fine detail (ridges, hairs, veins), light from the side and two or three strong colours. Flat, drawn patterns look cheap here.
- **Mirrors.** Three mirrors in an equal triangle, so every picture becomes a six-pointed pattern. One triangle side is 430 to 540 px at 720p. The small window on the picture drifts, so the pattern keeps changing.
- **Colour.** All of it comes from the pictures. Neighbouring scenes should share no main colour.
- **Eyepiece.** A round lens with a soft black edge, only at the start and the end.
- **Title stage.** A brown that is almost black (`#1B0E07`), with a ring of spiky 3D pollen, more blurred grains behind it, and the title in the middle.
- **Mark.** White and simple. Ours has six petals, because six is what the mirrors make.

### On-screen type (set in code)

- **Font:** Source Serif 4 (free, Google Fonts, in `kit/fonts/`).
- **Lines:** weight 430, 84 to 96 px at 1080p, white, centred, two to six words. One row in 16:9, two or three in 9:16. The name alone: weight 480, 108 px.
- **Title:** capitals, about 93 px at 1080p, letter spacing 0.1 em; a second row at about 51 px.
- **Readability:** darken the picture 40 to 80 percent in a soft oval behind the words. Check every line at phone size.

## Motion and pacing

- **Always turning.** The pattern turns about 5 degrees a second and drifts. It never stops, even under a held line.
- **Picture change:** either a cut, or the new picture grows from the middle of every mirror in about 0.55 seconds.
- **Gather:** the line starts as small copies all over the glass. The mirrors slide apart for about a second until one copy is left, and it turns level by 1.55 seconds.
- **Fold and lift:** a mirror sweeps through the old line in 0.3 seconds. The next line rises off a flipped copy of itself, like a reflection in water, in about 0.9 seconds, fast then slow.
- **Lock:** the line arrives in small pieces, as if each bit of glass bent it differently, and locks in 0.7 seconds.
- **Beat swaps:** the picture changes on every half beat (0.31 seconds at 96 beats a minute), six times. The words do not move. Once per video.
- **Title ring:** the pollen opens into a ring while the title fades in and its letters tighten, 0.7 seconds.
- **Fold to mark:** the mirrors close in on the name and break it into many small copies in 0.5 seconds, then the mark opens in the middle in 0.6 seconds with a small overshoot. The lens shuts in 0.8 seconds, then the name and mark come back on black.
- **Pacing:** about 3 seconds a scene, 15 to 40 seconds in all.

## Sound

Music only. No clicks, no whooshes.

- **Music:** pulsing and electronic, 92 to 96 beats a minute, with a clear beat. In our example the fast run comes first and the music lifts right after it, on the title. Use `sounds/music.ogg` unless I ask for a new one. Find its beats first, then place the fast run on them.
- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. Keep the music about 16 dB quieter than it.
- **Mix:** about -14 LUFS, true peak -1.5 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two or three short lines, a title, and the name. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Pictures.** Pick one specimen per scene plus seven for the fast run, with very different colours next to each other. Use `kit/tex/`, my photos, or model new ones with `kit/specimens/spec.py`.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one, and the render time.
4. **Stills.** Render one still per scene at full size, plus one halfway through each change. The pictures must look like real things under a lens before you go on.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Render** each scene with the kit (see `kit/README.md`). Keep the turn and drift continuous from one scene to the next.
7. **Join and mix** with `assemble.py`. The fast run must land on the beat.
8. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do keep the pattern turning, slowly, in every scene.
- Do pick pictures with very different colours, so each change is clear at a glance.
- Do let the mirrors move the words too. Lines fold in and out of the glass.
- Do keep each line to a few words and hold it for about two seconds.
- Do land every fast swap on the beat.
- Do light the subjects from the side, so ridges and hairs catch the light.
- Don't use flat, drawn patterns. The pictures must look like real things under a lens.
- Don't move the words while the pictures are swapping.
- Don't put the round black edge on every scene. It belongs to the start and the end.
- Don't use the fast swaps more than once.
- Don't add clicks and whooshes. The music does the work.
- Don't copy the example's words, name or mark. Copy the look.

## Style values

```yaml
style: Petal Scope
format: 16:9, 30 fps
colour:
  from-pictures: [violet, green, blue, amber, teal, burnt orange, magenta, gold, rose]
  lens: "#050506"            # eyepiece edge and title stage
  words: "#FFFFFF"
type:
  font: Source Serif 4       # free, Google Fonts
  line: { weight: 430, size: 84-96px at 1080p, centred }
  name: { weight: 480, size: 108px at 1080p }
  title: { weight: 480, capitals, size: 93px at 1080p, spacing: 0.1em }
  patch: { darkens the picture 40-80% behind the words, soft edge }
kaleidoscope:
  mirrors: 3, equal triangles
  cell: 430-540px at 720p    # side of one triangle
  turn: 5deg a second, never stops
  grow-swap: 0.55s, from the middle of every mirror
lens: { edge: soft black circle, opens: 0.6s, closes: 0.8s }
lines:
  gather: { mirrors slide apart: 1.05s, level: 1.25s }
  lift: { off its own reflection: 0.9s, ease-out }
  lock: 0.7s
beat-swaps: { every: half beat, count: 6, words: still }
title-ring: { 3D pollen, title in: 0.7s }
fold-to-mark: { fold: 0.5s, mark opens: 0.6s }
pacing: { scenes: about 3s, total: 15-40s }
sound:
  music: { 92-96 bpm, pulsing, builds to the fast run }
  sfx: none
  master: { loudness: -14 LUFS, true-peak: -1.5dB }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/petal-scope/) again and compare: every move in your video matches its clip there.
- Every line can be read at phone size.
- The pattern never stops turning, and it does not jump between scenes that share a picture.
- Each fast swap lands on the beat, and the words stay still.
- No two scenes next to each other have the same main colour.
- Every picture is one we made, one from the kit, or one I have the rights to.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and the final file plays from start to end with sound.
