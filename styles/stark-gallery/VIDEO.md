# Stark Gallery video style

A launch style for AI tools that make things. The stage is plain white or plain black, with nothing on it but one short line and the work. A prompt types in, a key goes down, "Thinking..." shimmers, and the results arrive as big, loud, saturated pictures. The interface is quiet so the pictures can shout. The film ends with the work out in the world.

## At a glance

| | |
|---|---|
| **Good for** | Launches of AI tools, agents and creative software, 30 to 60 seconds. |
| **Not good for** | Tutorials, talking-head videos and products with nothing to show. |
| **Best audience** | Marketing and creative teams, founders and early users, on a launch post, X, LinkedIn or a home page. |
| **Pros** | The results do the selling. Easy to follow, and it looks expensive. No image model or credits needed. |
| **Cons** | Lives or dies on the pictures. Six to eight strong ones are the minimum. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/stark-gallery
```

Then open and look at every image in `styles/stark-gallery/reference/` and pull a few frames from `styles/stark-gallery/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/stark-gallery/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Words, prompt bar, thinking stage, tiles and grids | **Code: HTML and CSS in headless Chrome** (Playwright), starting from `kit/` | Required, free |
| The ad pictures, the key press and the poster wall | **Blender** (`pip install bpy`, no app needed), starting from `kit/blender/` | Required, free. It runs on a plain processor. If you have your own finished pictures, use those for the ads |
| Sound effects | The set in `sounds/`: key, click, whoosh, tick, pop. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Python with OpenCV, the fonts in `kit/fonts/` | Free |

No paid image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, product demo (short), social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), the one request a user would type, and 6 to 8 pieces of work your product made (1080 px wide or more) | A web address, the names of the models or tools it runs on |
| Product demo | The same as a promo, plus the steps your product goes through | One screenshot per step |
| Social short | Product name and the one request | 3 or more pictures |

**General vibe (no pictures):** a social short can use a made-up brand, with its ads made in Blender from `kit/blender/`. Never show made-up ads as if a real customer ran them. A promo or demo always needs real work from my product.

**Does not make:** explainer of an idea with no product, thought leadership or testimonial (no faces). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up marketing agent called "Kestrel" making a campaign for a made-up hot sauce, "Yowl". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (35 s, 16:9, with the style's music and sounds) | Watch it first, start to end. Pull a frame every half second to see how each move builds |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moves caught halfway | The target for the cropped close-up, the thinking lines, the blurred tiles, the grid breaking up, the ticker and the changing headline |
| `reference/ads/` | The nine Blender ads | The target for how bold and how different from each other the pictures should be |
| `kit/` | The code for all six moves and every Blender picture | Start from this code. Change the words, product and pictures; keep the timing and easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product, my request and my pictures, not our hot sauce and marketing agent.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 and 4:5, stack the label above the pictures and show two masonry columns instead of three. The strip becomes one picture wide, the ticker steps upwards, the three language ads become one, and the wall is filmed closer so two posters fill the frame. Sizes below are for 1920x1080; scale them to the short side.
- **Two stages, nothing else.** White `#FAFAFA` for lines and finished work, black `#000000` for the prompt and the thinking. No gradients, texture or pattern behind anything.
- **The interface is grey.** Prompt panel `#1A1D20`, quiet text `#8A9096`, one white round send button. It has no accent colour, with two small exceptions: the pink and gold light that crosses "Thinking...", and the warm glow under the key.
- **The pictures are loud.** Hot pink, cobalt, yellow, lime, violet, orange, turquoise. One flat background colour per picture (two at most), one bold headline, hard sunlight, one clear idea. Every picture has a different layout: a tilt with a burst, nine bottles set up like bowling pins, a flat lay from above, a line-up, a spill, a box, a face-off, a pour, a close crop.
- **Big, always.** Lines are 75 to 125 px. A finished picture in the strip fills four fifths of the frame's height. Let close-ups and long lines run off the edge.
- **Words in the interface are set in code.** Headlines inside the Blender ads are drawn in code first, then hung on the wall in the scene, so real shadows fall on them. An image model never draws words.

### On-screen type (set in code)

- **Font:** Inter Tight (free, Google Fonts), slightly tight letters. The ad headlines use Dela Gothic One (free, Google Fonts), which also has Japanese.
- **Lines on white:** Regular, about 117 px, black, two to five words.
- **The one huge word:** Medium, about 354 px, then it shrinks to an 84 px label.
- **Labels beside or above pictures:** Regular, 81 to 96 px.
- **Prompt text:** Regular, 54 px in the bar, 264 px in the close-up.
- **Thinking lines:** Regular, about 138 px, on black.
- **End card:** SemiBold, about 345 px, black, with a 60 px grey web address under it.
- **Small interface text:** nothing a viewer has to read goes under 39 px. The two small notes in the bar are only there for looks.

## Motion and pacing

- **Lines type on** at 22 to 28 letters a second with a thin caret, then hold for about half a second. Once a line has settled it does not move.
- **The prompt bar:** the question types, then rises out of the way. The bar appears under it and opens from a single line to a panel in 0.45 seconds. Three pictures are dealt in from the right like cards, 0.15 seconds apart, and land in a fan with a small overshoot. The request types at about 22 letters a second.
- **The close-up:** a hard cut to only the last few words, 264 px, sliding left as they type. Then a hard cut to the return key, which goes down in 0.1 seconds with a warm glow under it.
- **Thinking:** the word shimmers with a pink and gold light that crosses it about every 1.8 seconds, beside a turning ring. Reply lines rise from a blur in 0.45 seconds and push it down. The long one runs off the right edge.
- **The work arrives:** a checklist on the left ticks about every 0.45 seconds. On the right, grey "Queued" tiles come up 0.11 seconds apart, then each one turns into a blurred picture and sharpens in 0.55 seconds. The columns drift up the whole time.
- **The grid:** pictures pop in 0.1 seconds apart in mixed shapes, hold for about a second over one plain line, then break up in 0.7 seconds into one strip of tall pictures that slides left. A picture enters the strip out of focus and is sharp by the time it is a third of the way in.
- **The ticker:** the huge words type at 8.5 letters a second, shrink to a label in 0.37 seconds, and a row of job titles steps along one place every 0.5 seconds. The middle one is black in a grey pill; the others are faded and slightly blurred.
- **The languages:** one ad, three times. Each headline wipes to a new language in 0.22 seconds, one ad after the other. Nothing else in the picture moves.
- **The wall:** start tight on one poster, then drift back for 3.6 seconds, fast at first, until the whole street of posters shows. A white line types over the road.
- **The end card:** a hard cut to white. The name sharpens from a blur in 0.45 seconds and the web address follows 0.45 seconds later. Hold for about 1.5 seconds.
- **Between scenes:** always a hard cut. Never a fade. Go back and forth between black and white scenes.
- **Pacing:** one idea every 2 to 8 seconds, with something new inside it about every half second. 30 to 60 seconds in all.

## Sound

Music carries it, with very few effects: about 11 a minute, plus soft key taps when the camera is close on typing.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. Tell me which voice you are using when you show the script. With a voice, keep the music about 14 dB quieter than it.
- **Music:** calm, steady electronic with a slow pulse, no vocals. Use `sounds/music.ogg` unless I ask for a new one.
- **Sound effects:** dry and small.

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Key | Each letter in the typed close-ups, and nowhere else | "One soft laptop key tap, dry, no room" |
  | Click | The return key going down (only once) | "A firm low keyboard press, dry, no tone" |
  | Whoosh | A few of the big changes: thinking to the checklist, the grid breaking up, the wall | "A short soft airy swish, no tone" |
  | Tick | The product name on the end card | "One bright high tick, very short" |
  | Pop | The web address | "A small soft round pop" |

- **Mix:** about -14 LUFS, true peak -1 dB or lower. The levels used are in `kit/assemble.py`.

## Build steps

**For the script (stage 2):**

1. **Script.** This style has no voice unless I ask for one, so the script is the words on screen. Write it as: the opening question, the one request a user would type (ending in two or three words that can stand alone in the close-up), two reply lines, four steps, a label for the grid, two short lines, one or two huge words with five or six short names to step through, a label for the languages, the line on the wall, then the name and web address. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per shot: the move, the words, the pictures it shows, the length, the sound. Save it as `storyboard.md`.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one.
4. **Pictures.** Use the work I sent. If I asked for a made-up brand, make a label and nine ads with `kit/blender/` (see `kit/README.md`). Try each one small first, and put them side by side: if two look alike, change one.
5. **Sheet.** Render one frame per shot with `kit/cap.py <move> <seconds> <dir> <frame>`, number them, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Moves.** Adapt the pages in `kit/`: `prompt`, `think`, `grid`, `type`, `localize`, `poster`. Each draws one exact moment with `render(t)`; the timings are constants at the top. Look at a few stills of each before rendering all of it.
7. **Voice,** if there is one, in one take with word timings. Fit the holds to it.
8. **Render and join** with `cap.py` and `assemble.py` (see `kit/README.md`).
9. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do keep the stage empty: one line and the work.
- Do make every picture a different layout and a different flat colour.
- Do go very big on the pictures and let things run off the edge.
- Do bring pictures in blurred and sharpen them, as if they were being made.
- Do cut hard between white and black.
- Do end with the work out in the world, then a short end card.
- Don't give the interface a colour. Grey, black and white, apart from one shimmer and one glow.
- Don't put pictures on a tinted or textured background.
- Don't use small text. If it can't be read on a phone, make it bigger or cut it.
- Don't add effects to every move. Leave most of them silent.
- Don't copy the example's hot sauce, marketing agent, words or names. Copy the look.

## Style values

```yaml
style: Stark Gallery
format: 16:9
stage: { white: "#FAFAFA", black: "#000000", nothing else behind the work }
colour:
  ink: "#0B0B0C"
  panel: "#1A1D20"         # prompt bar, queued tiles
  quiet: "#8A9096"         # small interface text
  shimmer: ["#F6D7B0", "#E9A0C8"]   # only inside "Thinking..."
  pictures: ["#FF62AE", "#1E2BFF", "#FFD51F", "#B9E813", "#6A24FF", "#FF5A1F", "#00B8B0"]   # swap for the brand's loudest colours
type:
  font: Inter Tight        # free, Google Fonts
  ad-headlines: Dela Gothic One     # free, Google Fonts
  lines: { weight: 450, size: 117px at 1080p, 2-5 words, centred }
  huge-word: { weight: 500, size: 354px at 1080p, shrinks to 84px }
  labels: { weight: 450, size: 81-96px at 1080p }
  prompt: { size: 54px at 1080p, close-up: 264px }
  thinking: { size: 138px at 1080p, runs off the right edge }
  end-card: { weight: 650, size: 345px at 1080p }
motion:
  typing: 22-28 letters a second, huge word 8.5
  prompt-open: 0.45s ease in-out
  picture-throw: { step: 0.15s, time: 0.34s, small overshoot }
  key-press: { down: 0.1s, hold: 0.1s, up: 0.26s }
  shimmer: one pass every 1.8s
  tile: { queued: 0.11s apart, blur to sharp: 0.55s }
  grid: { pop: 0.28s, 0.1s apart, break up: 0.7s }
  ticker: { every: 0.5s, slide: 0.3s ease in-out }
  language-wipe: 0.22s
  wall-drift: 3.6s, fast then slow
  scene-change: hard cut
pacing: { idea: 2-8s, something new: every ~0.5s, total: 30-60s }
sound:
  music: { calm steady electronic, slow pulse, no vocals }
  sfx: [key tap in close-ups, one low click, few whooshes, one tick, one pop]
  per-minute: ~11 plus key taps
  master: { loudness: -14 LUFS, true-peak: -1dB }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/stark-gallery/) again and compare: every move in your video matches its clip there.
- No two pictures share a layout, and every headline reads at phone size.
- Settled words don't shake or drift (see "Nothing ever shakes" in `playbook.md`).
- Every scene change is a hard cut.
- The interface has no colour in it, apart from the light in "Thinking..." and the glow under the key.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right in every language, and every figure about my product came from me.
- The final file plays from start to end with sound.
