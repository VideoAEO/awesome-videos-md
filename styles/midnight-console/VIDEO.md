# Midnight Console video style

A device film in the dark. It opens on one metal part, head on, while a line of small white terminal type writes itself across the middle. A half-second glitch full of code cuts to the insides: first as white x-ray lines, then as real parts that drop into place. The camera flies low over the circuit board to the chip, which turns into a heat map, a flash of lime code and then real colour. After a beat of pure black the whole product appears on a glowing white table, in hard cuts of midnight-blue metal. It ends when the product switches on and the mark flickers up on black.

## At a glance

| | |
|---|---|
| **Good for** | Launching a device, a chip, a machine or a car part in 30 to 60 seconds, and teasers that show one part and hold back the rest. |
| **Not good for** | Tutorials, friendly or playful brands, talking-head videos. |
| **Best audience** | Technical buyers, press and fans, on a launch page, YouTube, X or an event screen. |
| **Pros** | Looks like a high-end product shoot with free tools: no camera, no image or video model. Very few words to write. |
| **Cons** | Slow to render: about two hours for 35 seconds on a computer with no graphics card. Your product has to be modelled in 3D. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/midnight-console
```

Then open and look at every image in `styles/midnight-console/reference/` and pull a few frames from `styles/midnight-console/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/midnight-console/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the typed lines from my content, plus a spoken script only if I want a voice, and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6**: it writes the 3D scenes, and this style depends on them) | Required |
| The product, its insides, the light and the flight | **Blender** through its Python module (`pip install bpy`), starting from `kit/` | Required, free |
| Terminal type, glitches, x-ray lines, heat map, chip, mark | **Python** with NumPy, OpenCV and Pillow, starting from `kit/comp.py` | Required, free |
| Your product's shape | A 3D file (STEP, OBJ, GLB or Blender), or 6 or more photos from different sides | A made-up device in the same style (general vibe only) |
| Sound effects | The set in `sounds/`: typing, rise, boom. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have |
| Assembly | ffmpeg, the Kode Mono font | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, thought leadership, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), a 3D file or 6 or more photos of the product (1600 px wide or more), and two or three true facts for the typed lines | Photos of the insides, brand colour for the metal |
| Thought leadership | The idea in one sentence and one solid object that stands for it | A logo |
| Social short | Product name, a logo and one part of the product to tease (3 or more photos of it) | A date for the last line |

**General vibe (no product files):** thought leadership can use a made-up device. Never show made-up figures as if they were real ones about my product.

**Does not make:** product demo, explainer, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up small projector called "Tarrow One". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (35 s, 16:9, with the style's music and sounds) | Watch it first, start to end. Step through the glitches and cuts frame by frame |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moments caught halfway | The target for the type blocks, the glitch, the parts falling, the lime code, the chip and the lamp |
| `kit/` | The code for every scene | Start from this code. Change the product, the parts and the words. Keep the light, the camera feel and the timing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product and my words, not our projector.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, turn the product so its long side runs up the frame and set the type smaller.
- **Stage.** Pure black `#000000`. At least half of most frames has nothing in it.
- **Metal.** Bead-blasted, midnight blue: `#1A2133` in shadow, `#5B6680` where light lands. Rounded edges on everything, because the edge is what catches the light. If my brand has a metal colour, use it, but keep it dark.
- **Light.** One or two long, soft strips and nothing else. The light slides along the edge while the camera barely moves.
- **The first part.** One round part of the product seen head on. Ours is the lens iris. A fan, a dial, a wheel or a speaker works too.
- **X-ray.** White lines on black, drawn from the edges of the real 3D insides, with a faint glow. The moving part keeps moving.
- **The insides.** Real parts: board, chips, coils, screws. Dense and small. They must look built, not decorated.
- **Heat map.** Navy, blue, teal, green, yellow, orange. The chip is the hottest thing. Dark streams of air part around it.
- **Code.** Our own lines, never real source code from anyone. White on black in the glitches, navy on lime `#A8D985` or lime on black after the heat map.
- **Plinth.** A plain slab that glows white, in a black room, with a few faint dark rings behind it.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Kode Mono Medium (free, Google Fonts).
- **Main line:** capitals, about 56 px at 1080p, letter gap about a quarter of the size, one line, centred across the shot, `#EDF2F2`. Two to four words.
- **Effects on it:** faint scan lines, a half-width block cursor, white blocks that cover 2 to 6 letters for a few frames, now and then a few slanted letters.
- **End lines:** about 40 px at 1080p, two lines under the mark.

## Motion and pacing

- **Typing:** about 15 letters a second. A block wipes the line out in about 0.3 seconds.
- **Glitch:** 0.5 to 0.6 seconds. Hard-edged blocks on a coarse grid, a new layout every two or three frames, each showing black, a slipped copy, the next shot or code at one of three sizes. More of the next shot shows as it goes on.
- **X-ray:** comes into focus in about a third of a second. A light band crosses in about 0.7 seconds and leaves the real parts behind.
- **Parts snap:** they hang apart, drifting, then drop into place in about 0.4 seconds each, 0.05 seconds apart. Cut away while the lid is still falling, so the closed product is not seen yet.
- **Flight:** about four seconds, one low camera path over the board, leaning about 15 degrees past the fan, slowing onto the chip. The picture jumps brighter three times and fades back in 0.2 seconds.
- **Heat, code, chip:** heat map for 1.75 seconds, lime code for 0.25, black code for 0.3, the chip in real colour for 0.8, one more flash, then pull back and fade.
- **Rush:** six or seven looks in under a second, 3 or 4 frames each (code, x-ray, heat map, chip, parts).
- **Black:** half a second to a second of black and silence before the product.
- **Reveal:** from straight above to a low angle in about 1.8 seconds, slowing all the way.
- **Product shots:** hard cuts every 1.5 to 2.1 seconds. No transitions.
- **Switch-on:** the lamp stutters for 0.3 seconds, then stays on, and the plinth dims.
- **Mark:** its parts flicker for about a second before they settle.
- **Pacing:** one slow opening, a rush in the middle, black, then the product. 30 to 60 seconds in all.

## Sound

A low electronic pulse that builds, and one big moment: a rise that stops dead at the cut to black, silence, then a hit as the product appears.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. With a voice, keep the music about 14 dB quieter than it.
- **Music:** use `sounds/music.ogg` unless I ask for a new one. Line its lift up with the reveal, and stop it on the last cut to black.
- **Sound effects:**

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Typing | Each line typing in (trim to its length) | "Quiet mechanical keyboard typing, fast and steady" |
  | Rise | The last second before the black (once). It stops on the cut to black | "A low engine hum that swells for one second and stops dead" |
  | Boom | The reveal, and quieter on the mark | "A deep soft low hit with a short tail" |

- **Mix:** about -16 LUFS, true peak -1.5 dB or lower. The levels used are in `kit/assemble.py`.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: one or two typed lines for the opening part, what the insides show, one or two lines for the product shots, two facts for the last product shot, and two short end lines. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Model the product.** Build it in Blender from my files: the outside with its real edges, ports and logo, and the main parts inside.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one, and give me the render time: time one frame of each shot and multiply.
4. **Stills.** Render one still per shot. The metal must look like a photo before you go on. If it does not, fix the edges and the light first.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Preview** each shot at half size, a frame every half second, and fix anything the camera clips through.
7. **Render** the shots with the kit (see `kit/README.md`).
8. **Draw on top** with `comp.py`: type, glitches, x-ray, heat map, chip and mark.
9. **Voice,** if there is one, in one take with word timings. Fit the holds to it.
10. **Join and mix** with `assemble.py`.
11. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do leave at least half of most frames black.
- Do light the metal with one long, soft light and move the light, not the product.
- Do keep the type small, one line at a time, right across the middle of the shot.
- Do save colour for one short section, so it feels like a peak.
- Do put half a second to a second of black and silence before you show the whole product.
- Do show the same insides three ways: as lines, in colour and as real parts.
- Don't show the whole product early. Start with one part of it.
- Don't use smooth fades. Cut hard, or glitch for half a second.
- Don't let code panels stay long enough to read. They are texture.
- Don't type long sentences. Two to four words is enough.
- Don't copy the example's projector, words or name. Copy the look.

## Style values

```yaml
style: Midnight Console
format: 16:9, 30 fps
colour:
  stage: "#000000"          # at least half of most frames
  metal: { shadow: "#1A2133", lit: "#5B6680" }
  type: "#EDF2F2"
  plinth: "#E9ECF2"
  heat: ["#0D0533", "#29297F", "#2B61A8", "#1FA1AD", "#29DB94", "#BDF254", "#FFEB40", "#FF8C1F"]
  code-lime: "#A8D985"
  chip-gold: "#C79E3D"
type:
  font: Kode Mono Medium    # free, Google Fonts
  line: { size: 56px at 1080p, letter gap: 0.25em, capitals, one line, centred }
  effects: [scan lines, half-width block cursor, inverted block on 2-6 letters, slanted letters for 3 frames]
  end-lines: { size: 40px at 1080p }
typing: { in: 15 letters a second, block-wipe-out: 0.3s }
light: one long soft strip, moves 1.5-2.5s per shot
camera: { drift: always, lens: 50-85mm, focus: shallow in close-ups }
moves:
  glitch: { time: 0.5-0.6s, grid blocks, new layout every 2-3 frames, code at 3 sizes }
  lens-open: 0.85s, fast then slow
  parts-snap: { each: 0.42s, gap between parts: 0.05s }
  flight: { time: 4.2s, bank: 15 degrees, flashes: 3 of 0.2s }
  heat: { hold: 1.75s, code flash: 0.25s lime + 0.3s black }
  reveal: { from above to low: 1.8s, slows all the way }
  lamp: { stutter: 0.3s, then on }
  mark: { flicker: 1s }
pacing: { first part: 5-7s, rush: a cut every 0.3s, black: 0.5-1s, product shots: 1.5-2.1s, total: 30-60s }
sound:
  music: { low electronic pulse, 120-140 bpm, builds }
  sfx: [typing, one rise, one hit on the reveal, one low boom on the mark]
  master: { loudness: -16 LUFS, true-peak: -1.5dB }
voice: none (optional)
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/midnight-console/) again and compare: every move in your video matches its clip there.
- Every typed line stays on screen, complete, for at least half a second.
- The type is readable over every shot. If the metal behind it is bright, darken the shot, not the type.
- The ports, vents, buttons and logo match my real product.
- The insides look the same as lines, in colour and as real parts.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
