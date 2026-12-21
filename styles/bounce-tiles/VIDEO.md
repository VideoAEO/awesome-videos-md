# Bounce Tiles video style

A 3D motion-design reel in deep plum and violet. A small glowing white ball bounces across a dark floor of square tiles, and every tile it touches lifts and lights up in violet and pink. Each scene is built from the same tiles, with a hard cut between them: a fanned ring of petals, a staircase rising to the ball, a wave of steps, a ring of scattered blocks, a twisting tower. Short white phrases build word by word above the action, and the ball's path is a thin white line. It suits a brand or agency reel, a launch teaser, or a values or manifesto film.

## At a glance

| | |
|---|---|
| **Good for** | Brand and agency reels, launch teasers and manifesto or values films (15 to 45 seconds) told in short phrases. Social shorts with one rhythm-led idea. |
| **Not good for** | Product demos (no screens), testimonials and explainers that need diagrams or detail. Light, warm or playful brands. |
| **Best audience** | Design-aware audiences: agencies, creative studios, tech and gaming brands, product launches. Premium, rhythmic, techy taste. |
| **Pros** | One simple object (a ball) and one material (tiles) make every scene, so it feels coherent and expensive. Very rhythmic: the bounces become the edit. |
| **Cons** | Real 3D: best in Blender, which takes time to set up and render. Says little: one short phrase per scene. Needs care so tiles don't flicker. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/bounce-tiles
```

Then open and look at every image in `styles/bounce-tiles/examples/keyframes/` and pull a few frames from `styles/bounce-tiles/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/bounce-tiles/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Tiles, ball and every 3D scene | **Blender** (free): a tile grid, an exact bouncing ball path, tiles lifting on contact, a camera that follows. The style is model-based 3D: the same tiles and ball in every shot on exact camera paths | A 2.5D version in code from `kit/tiles.py` (isometric tiles drawn in Python, lifting on contact). Flatter, no real depth of field, still reads |
| Words | **Code**: HTML and CSS in headless Chrome, or Pillow, composited over the render | Required, free |
| Sound effects | The set in `sounds/`: tap, clack, whoosh, rise, chime. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, and the free font named under "Look" | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo (teaser, brand reel), thought leadership (manifesto), social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | A logo (SVG or transparent PNG) and the name or web address for the end | Brand colours (one deep base, two glow colours) |
| Thought leadership | None; the source link if there is one | A logo |
| Social short | None | A logo |

**General vibe (no screenshots):** Every type here already needs no screenshots: the style never shows screens.

**Does not make:** product demo (it shows no product screens), explainer (no room for detail or diagrams) and testimonial (no faces or quotes). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style (rebuilt with our own words and a made-up studio; every tile, ball and word drawn in code by `kit/engine/`). Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|------|------------|---------------|
| `examples/preview.mp4` | Our own example (18 s, 16:9, with the style's music and sounds) | Watch it first, start to end. Pull frames every 0.1 s around the hard cuts to see how each scene starts already in motion |
| `examples/keyframes/` | Six frames from it, one per move: lift, petals, stairs, wave, orbit, impact | Check every still and shot against them |
| `kit/` | The code that drew the example | A starting point for the scenes in code |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video. The timings in "Motion and pacing" below are the pacing model.

Copy the look, not the content: the example's words and studio name are made up. Never show another company's logo, names or words.

## Look

- **Frame.** Made for 16:9, 1920x1080. Words sit centred just above the action. For 9:16 (1080x1920) frame the tiles from higher up so the floor fills the lower two thirds and towers run up the middle; words in the top third. For 4:5 (1080x1350) use the 16:9 shots framed slightly tighter. Sizes below are for 1920x1080; scale them to the short side.
- **Stage.** A deep plum-black `#14081F` to `#0C061E` space with a soft purple haze at the top and heavy depth of field.
- **Tiles.** Square tiles with slightly rounded edges, dark indigo `#1C1640` at rest with a faint edge light. When touched or lifted they glow: indigo-blue `#403DC2`, violet `#6A53D7`, magenta-pink `#B84AE1` to `#FF72FF` at the hottest. Glossy tops, matte sides.
- **The ball.** A small white-lavender sphere (about 30 px on screen) with a soft glow and a bright core. Its path is a thin white line (1 to 2 px, 70 percent opacity) that trails behind it.
- **Scene shapes made of tiles.** A flat floor grid; a ring of fanned petals; a staircase or ramp rising to the ball; a wave of steps; a loose ring of scattered blocks; a twisting tower; a large tilted glass slab with a pink edge for the end.
- **Words.** White, short phrases, centred, building word by word; the next word waits in dim grey before it lights. The phrase leaves by dimming word by word from left to right just before the cut.
- **End card.** A small white line ("designed by" style credit or a call to action) and my web address, centred on plain plum, my logo above if I have one.
- **Words are never drawn by the renderer.** Every word on screen is set in code and composited over the render.

### On-screen type (set in code)

- **Font:** Manrope (free, Google Fonts), SemiBold, about 60 px, white (a double-storey a and a single-storey g). If I said yes to a site's brand and its font is free, use that.
- **Waiting words:** the same size at 30 percent opacity, lit one by one as the voice reaches them.
- **Arrival:** each word shows at 30 percent about 0.15 s early, then brightens to 100 percent in about 0.2 s; a new word every 0.3 to 0.6 s. The phrase leaves by dimming left to right, about 0.1 s apart, and is gone by the cut.

## Motion and pacing

- **The ball drives everything.** Every bounce lands on a beat; every landing lifts or lights a tile. The camera follows the ball smoothly.
- **Hard cuts between scenes.** Each scene is its own tile shape and lasts 2 to 4 seconds; the change is a hard cut, right after the phrase has dimmed away. Inside a scene the tiles move all the time: they rise under the ball (about 0.4 s each, small overshoot, 0.05 s apart), flare as it passes or light up where it lands. The camera trucks across the scene and is never still.
- **Lift and glow.** A tile the ball touches rises a little and glows magenta, then cools to violet and settles.
- **Quiet start, louder end.** In this style the music builds from about -24 LUFS in the first seconds to about -10 LUFS from 12 seconds on; the bounces get bigger with it.
- **How it is timed** (27.6 seconds, the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 3 s | A dark tile floor; tiles rise and light into a stepped pyramid as the ball bounces over them; the title builds word by word |
  | 3 to 6.5 s | The tiles fan into a ring of petals; the ball runs round it lighting each petal pink |
  | 6.5 to 8.5 s | Scattered blocks in a cloud, the ball drops through on a line; a short phrase |
  | 8.5 to 12 s | A staircase rises to the ball; then a wave of steps with the ball riding the crest |
  | 12 to 15 s | A loose ring of scattered blocks; the ball runs round it; a phrase |
  | 15 to 18 s | Back to a tilted floor lit from below; the ball bounces on a line |
  | 18 to 20 s | A twisting tower of tiles, glowing pink at the top |
  | 20 to 24 s | A large tilted slab with a pink edge; a call to action |
  | 24 to 27.6 s | End card: credit line and web address on plain plum |

## Sound

Target sound: no voice and no sound effect stands out above the music. One building electronic track (about 77 beats a minute) carries the whole reel. The effects below are planned additions; the sounds in `sounds/` were picked by their descriptions and levels, not by ear.

- **Voice:** one take for the whole script (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear library voice and tell me which. Get word-level timings with it. Direct it as confident and steady, a little slow, leaving room for each phrase to build on screen. Many videos in this style use no voice, words and music only: ask me in stage 1.
- **Music:** one building electronic track, quiet at first and fuller from the middle, no vocals. Use `sounds/music.ogg` unless I ask for a new one. About 10 LU under the voice; the bounces land on its beat.
- **Sound effects:** a few small sounds, each on the exact frame of the thing it marks. Use the set in `sounds/` (`tap.ogg`, `clack.ogg`, `whoosh.ogg`, `rise.ogg`, `chime.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Tap | Every bounce of the ball on a tile | "A tiny hard tap, glassy, very short" |
  | Clack | Tiles snapping into a new shape | "A short soft plastic clack" |
  | Whoosh | The camera swinging to a new scene, the ball dropping fast | "A short soft air swish" |
  | Rise | A staircase or tower rising | "A short upward digital swoop" |
  | Chime | The end card | "A soft two-note confirmation chime" |

- **Mix:** voice normalised to about -16 LUFS. Tap about 22 dB under, clack about 20 dB under, whoosh about 18 dB under, rise about 20 dB under, chime about 20 dB under (under the voice). Then the full mix to -14 LUFS with a true peak of -1.5 dB. With no voice, set the music to about -16 LUFS and keep the effects at the same distance under it.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the script as six to nine short phrases of two to five words each, about 110 to 130 words a minute if voiced, 15 to 45 seconds. Keep every fact in the source. Under each phrase, name the tile shape that carries it (floor, ring, stairs, wave, block ring, tower, slab). Show me the script as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the phrases into scenes of 2.5 to 4 seconds, one tile shape per scene. For each: the phrase, the shape, the ball's path, how the tiles react to the ball, the camera move, and which sounds land on which bounces. Save it as `storyboard.md`.
3. **Cost check.** Say which tools you will use and which free fallbacks. Look up the current credit cost of any paid tool, tell me the total, and offer the free route if it is high.
4. **Blender scene.** Set up one Blender scene: a grid of rounded square tiles with a glossy top material whose emission can be driven (indigo to violet to magenta), one emissive white ball, and a camera with depth of field. Key the ball path first, then drive each tile's lift and glow from its distance to the ball. Render one still per scene for the storyboard sheet and put three frames from `examples/keyframes/` beside them. Without Blender, draw the stills with `kit/engine/` (three.js) or `kit/tiles.py`.
5. **Sheet.** Build one frame per shot at the video's size with the words on, put them on one sheet, numbered, with the voice line and the transition under each, and three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings (skip if I chose no voice). If I recorded it myself or used another tool, get the word timings with Whisper. Work out when each shot starts and nudge the changes onto the nearest beat of the music.
7. **Frames.** Render the scenes from Blender at 30 fps (or draw them with `kit/tiles.py` without Blender), then composite the words in code. Set every bounce on a beat of the music before rendering.
8. **Check frames.** Before the full render, render single frames at the busiest moments and compare them with `examples/keyframes/`. Fix tiles that flicker or z-fight, a ball path line that jitters, a glow that clips to flat white, words over a bright tile.
9. **Sound.** Place the effects from `sounds/` on their frames, add the music, and mix. `sounds/README.md` gives the level for each sound.
10. **Deliver.** One MP4 at the size I chose in stage 1 (1920x1080, 1080x1920 or 1080x1350), 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do make every scene from the same tiles and the same ball.
- Do land bounces on the beat.
- Do cut hard to the next scene every 2 to 4 seconds, after the phrase has dimmed away.
- Do keep phrases to five words or fewer.
- Don't add other objects, characters or screens.
- Don't use colours outside plum, indigo, violet and magenta (plus the white ball).
- Don't light the whole floor at once: the glow belongs near the ball.
- Don't copy another video's phrases. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/bounce-tiles/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without anyone else's logo, names, words or figures.
- Every bounce lands on a beat (check five against the waveform).
- No tile flickers between frames.
- Every phrase is readable on a phone.
- Every on-screen word is spelled right, and no text is cut off at the video's size.
- The voice (if any) is clear over the music and effects for the whole video.
- The final file plays from start to end with sound.
