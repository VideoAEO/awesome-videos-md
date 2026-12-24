# Steel Stretch video style

Huge capital words, lit like brushed steel, that stretch to fill the whole black frame. Each new word lands on the beat and squeezes the ones already there: rows get shorter, letters get wider, and every row keeps touching both edges. A metal product is lit the same way, so it can sit in a row like a word and turn. Between bursts of words the camera skims the metal up close, flies out of a tunnel of light, or looks at the product's insides drawn in glowing lines. Colour appears only there and on the verbs.

## At a glance

| | |
|---|---|
| **Good for** | Product launches and promos with short, strong facts, 20 to 80 seconds. |
| **Not good for** | Tutorials, long explanations, calm voice-overs. |
| **Best audience** | Buyers and fans, on a launch page, YouTube, X or an event screen. |
| **Pros** | Hits hard with very few words. Free tools only. The product looks like a studio film. |
| **Cons** | Every word must be short. The metal product takes about an hour and a half to render without a graphics card. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/steel-stretch
```

Then open and look at every image in `styles/steel-stretch/reference/` and pull a few frames from `styles/steel-stretch/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/steel-stretch/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6**: it builds the product in 3D, and the metal has to look real) | Required |
| The product in metal | **Blender** through its Python module (`pip install bpy`), starting from `kit/grinder.py` | Required, free |
| Words, light, lit drawing, tunnel, dial | **Python** with skia-python and fontTools, starting from `kit/steel.py` | Required, free |
| Your product | Photos from the front, back and top, or a 3D file | A made-up product (general vibe only) |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Sound effects (optional) | None in our example. With **ElevenLabs** connected, short metal hits and whooshes from the prompts under "Sound" | Music only, as in the example |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have |
| Assembly | ffmpeg, the Roboto Flex and Roboto Mono fonts (in `kit/fonts/`) | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, social short, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, three to six short facts with real figures, and 2 to 4 product photos (1600 px wide or more) or a 3D file. For software: an app icon (1024 px) or one screenshot (1600 px wide or more) | Logo, brand colour for the verbs |
| Social short | Product name and two facts | Logo |
| Thought leadership | The idea in one sentence, cut into 8 to 15 short words | A logo |

**General vibe (no screenshots):** a social short or thought leadership video can use a plain steel object, or words alone. Never show made-up figures as if they were real ones about my product.

**Does not make:** tutorial, product demo, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up coffee grinder called "Tamsel". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (26 s, 16:9, with the style's music) | Watch it first, start to end. Pull every frame through one word change |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moments caught halfway | The target for a row squeezing in, letters flipping, the light sweep, the tunnel and the wall of facts |
| `kit/` | The code for every scene | Start from this code. Change the words, the product and the drawing; keep the light, the stretch and the timing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my words and my product, not our grinder.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 24 frames a second. For 9:16, use three to five rows and keep one word to a row.
- **Background.** Pure black, always. No gradient, no texture.
- **Rows.** One to three rows, 28 px from the edges and 24 px apart at 1080p. Every row of steel words touches both edges; only the coloured verbs and the end name sit in the middle. Change the width of the letters to make a word fit, never the edges, and never squash a font that has no width setting.
- **Small stacks.** Little words (ON, ONE, BY) pile up in two lines beside a big one, at the same total height.
- **Steel light.** Letters are mid grey `#858589`. A wide, soft pool of white slides across them at a slight angle, all the time. A thin shade sits just inside every edge and a trace of grain over the top.
- **The product.** Metal, lit by two tall soft lights at the sides and a soft one above, on nothing. Its greys must match the words so it can stand in a row as one of them.
- **Metal up close.** The most detailed surface of the product, shot so near that it reads as a landscape, with a thin slice in focus.
- **The lit drawing.** What the product does inside, as thin lines on black, tilted like a table top. Pieces light up one after another.
- **The tunnel.** Long streaks of light from one far point: a few wide and blurred, many thin and sharp.
- **Colour.** One run: blue `#3E54FF`, violet `#703AFF`, pink `#D678D6`, peach `#FFC4A0`. Only in the drawing, the tunnel and the verbs. If I gave a brand colour, build the run around it.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Big words:** Roboto Flex (free, Google Fonts), capitals, width 25 to 151, weight 660 at the narrowest to 880 at the widest.
- **Wall of facts:** Roboto Flex, about 120 px tall at 1080p, up to seven lines, each stretched to both edges, one time only.
- **Typed note:** Roboto Mono, 53 px at 1080p, grey `#8D8A99`, key words near-white `#F4F0FF`.

## Motion and pacing

- **On the beat.** Every word change and every cut lands on a beat of the music. In our example a beat is 0.375 seconds.
- **Stretch:** a new row pushes in from below and takes its height from the others. They get shorter and their letters wider in about 0.3 seconds, fast first, with a tiny overshoot. The new word starts thin and gets heavy in 0.22 seconds. Once all rows are in, hand the height from one row to another on later beats.
- **Roll:** each letter comes in from the right, very wide and showing the wrong letter, and turns narrow and right in 0.3 seconds. Letters start 0.04 seconds apart.
- **Product in a row:** it rises into a gap between two words while turning, then makes one full turn in 1.2 seconds once the words have settled.
- **Metal up close:** 2 to 3 seconds. Skim low, then lift until the camera looks straight at the surface.
- **Lit drawing:** light runs round each ring in about 1.2 seconds, neighbours in opposite directions. Each piece flashes and fades in about 0.4 seconds, leaving its outline on.
- **Verb:** one word in the moving colour run for about 0.9 seconds, then a cut to a simple picture of what it does.
- **Tunnel:** full speed for 1 second, then the product grows from a dot to full size in 0.85 seconds as the streaks slow to a tenth.
- **Wall of facts:** start from black. A new line every half beat rises from below into the next place, in reading order. Hold it for at least a second.
- **Close:** the product turns from a top view to the front, then the name stretches out under it.
- **Pacing:** three to four fast words, then one picture held for 1 to 3 seconds. 20 to 80 seconds in all.

## Sound

Hard, fast drums carry the film, and the words are cut to them.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. With a voice, keep the music about 14 dB quieter than it and hold each word longer.
- **Music:** `sounds/music.ogg`, 160 beats a minute, starts on a bar. If I ask for another track, find its beat first and set `B` in `kit/steel.py` to one beat in seconds.
- **Sound effects (optional):** our example has none.

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Metal hit | A full-frame word landing | "A short tight metal hit, dry, no ring" |
  | Whoosh | The tunnel, a product turn | "A fast deep whoosh passing the listener, no tone" |

- **Mix:** about -15 LUFS, true peak -1.5 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as screens, one line per screen, each with its rows marked. One to four words a screen, none longer than ten letters. Add the lit drawing, the verb and what it shows, the wall of facts (five to seven lines), and the last line. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Beat sheet.** Give each screen a number of beats: one for a full-frame word, four to eight for a stack or a picture. Save it as `storyboard.md`.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one, and give me the render time: time one Blender frame of each shot and multiply.
4. **Product.** Build it in Blender and render one still from the front, one from above and one up close. It must look like real metal before you go on. If it does not, fix the lights first, then the roughness, then the small details (rounded edges, engraved marks).
5. **Sheet.** Render one still per screen, number them, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Render the product shots** (see `kit/README.md`): a full turn with a clear background, the close-up flight, and the top-to-front move.
7. **Voice,** if there is one, in one take with word timings. Fit the beats to it.
8. **Change the words** in `kit/steel.py`, one function per screen, and check a sheet of stills for each.
9. **Join and mix** with `assemble.py`. The first word must land on the first beat of a bar.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do make every row of steel words touch both edges of the frame. Change the letter width, never the edges. Only the coloured verbs and the end name sit in the middle.
- Do change words on the beat. Only the wall of facts goes faster, a line every half beat.
- Do keep light sliding across the letters, even when nothing else moves.
- Do light the product like the words, so it can sit in a row as one of them.
- Do save colour for the inside of the product, the tunnel and the verbs.
- Do after three or four fast words, hold one picture for a second or two.
- Don't stretch a font by squashing it. Use one with a real width setting.
- Don't put more than three rows on screen, except for the one wall of facts.
- Don't use colour on ordinary words. It should mean "this is what it does".
- Don't write long words or full sentences in the big type.
- Don't leave empty margins round the steel words. Tight edges are the style.
- Don't copy the example's grinder, words or name. Copy the look.

## Style values

```yaml
style: Steel Stretch
format: 16:9, 24 fps
colour:
  background: "#000000"
  steel: { shade: "#858589", light: "#FCFCFC" }
  run: ["#3E54FF", "#703AFF", "#D678D6", "#FFC4A0"]   # inside parts, tunnel, verbs only
type:
  big: Roboto Flex             # free, Google Fonts, width 25 to 151
  weight: 660 when narrowest, 880 when widest, capitals only
  note: Roboto Mono, 53px at 1080p
layout: { margin: 28px at 1080p, gap between rows: 24px, rows: 1-3 (wall of facts: up to 7), every steel row touches both edges, verbs and end name centred }
light: { pool of white sliding over grey, angle: 12deg, crosses in about 1.6s }
beat: 0.375s                   # 160 bpm; anything from 0.34s to 0.4s works
words:
  land: { on a beat, thin to heavy in 0.22s }
  stretch: { 0.3s, fast start, tiny overshoot }
  roll: { 0.3s a letter, 0.04s apart, wide to narrow, wrong letters first }
  verb: { 0.9s, colour run slides across }
product: { turns: full turn in 1.2s, sits in a row between two words }
macro: { 2-3s, shallow focus, low skim that lifts }
lit-drawing: { sweep: 1.2s a ring, each piece fades in 0.4s }
tunnel: { rush: 1s, arrive: 0.85s }
wall-of-facts: { a line every 0.19s (half a beat), rising from below in reading order }
pacing: { words: 0.34-0.4s each, pictures: 1-2s (the lit drawing up to 3s), total: 20-80s }
sound:
  music: { 90 bpm felt as 180, or 160; hard drums }
  sfx: optional
  master: { loudness: -15 LUFS, true-peak: -1.5dB }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/steel-stretch/) again and compare: every move in your video matches its clip there.
- Every row of steel words touches both edges in every held frame. No letter is cut off, squashed or touching the next one.
- Every word change lands on a beat: check three of them against the sound.
- The product's greys match the words beside it.
- Colour appears only in the drawing, the tunnel and the verbs.
- Someone who has not seen it can read every screen the first time.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
