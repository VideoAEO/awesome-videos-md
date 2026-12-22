# Night Relay video style

A software launch set in a deep blue night. A ring of light circles the product name, glass cards float in 3D, and small orange and blue stars twinkle. In between, the camera drops into the product: a glowing ask bar, a glossy cursor, cards that light up as the answer arrives. Short pale chapter cards break it into parts.

## At a glance

| | |
|---|---|
| **Good for** | Software launches, new features, integrations and AI products, 20 to 70 seconds. |
| **Not good for** | Warm or playful brands, tutorials and talking-head videos. |
| **Best audience** | Software buyers and users, on a launch post, LinkedIn, a release note or a home page. |
| **Pros** | Looks premium and calm with nothing but code: no image or video model. Chapter cards make longer launches easy to follow. |
| **Cons** | Every video in this style is dark and blue. Needs a few product screens to redraw. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/night-relay
```

Then open and look at every image in `styles/night-relay/reference/` and pull a few frames from `styles/night-relay/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/night-relay/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Rings, stars, glass cards, product screens | **Code: HTML and CSS in headless Chrome** (Playwright), starting from `kit/` | Required, free |
| Sound effects | The set in `sounds/`: whoosh, press, toggle, sparkle. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Python with OpenCV, the Montserrat and Inter fonts (in `kit/fonts/`) | Free |

No image or video model is needed: every shot is drawn in code. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, product demo, explainer, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), two to four features, and two to four product screenshots (1600 px wide or more) to redraw | Brand colour, the question a user would ask the product, real figures for the cards |
| Product demo | A screen recording or four to six screenshots of the one flow (1600 px wide or more), and a logo | Real figures for the answer cards |
| Explainer | None in the general vibe: the idea told with the ring, glass cards and chapter cards | A logo, one or two screenshots |
| Social short | None in the general vibe | A logo, one screenshot |

**General vibe (no screenshots):** an explainer or social short can use plain, unbranded glass cards and one simple made-up panel. Never show made-up figures as if they were real ones about my product. A promo or demo always needs my real screens; redraw them as clean panels in Inter, so the text stays sharp when the camera moves. Never paste a screenshot in.

**Does not make:** thought leadership or testimonial (no faces). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up help desk called "Vantrell" and its launch "Vantrell Bridge". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (23 s, 16:9, with the style's music and sounds) | Watch it first, start to end. Pull a frame every half second to see how each move builds |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Five frames of moves caught halfway | The target for the cards docking, the name swinging in, the press, the light running round the cards and the switches |
| `kit/` | The code for all seven moves | Start from this code. Change the words, screens and colour; keep the timing and easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product, my screens and my words, not Vantrell.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 and 4:5, stack the name over its ring, show one glass card at a time and put the ask bar across the middle. Sizes below are for 1920x1080; scale them to the short side.
- **The night.** Near-black navy `#020A17` everywhere, with one soft blue light `#1E6FD9` behind whatever matters, fading through deep blue `#06203F`. Twenty to thirty small four-point stars, orange `#FF8A5B` and blue `#4BA3FF`, twinkle slowly.
- **The ring of light.** A tilted ellipse round the name, drawn as a comet: a bright ice `#8CC8FF` head, a fading tail, three soft glow layers. It passes behind the name and in front of it. It comes back whenever the name is on screen.
- **Glass cards.** Rounded (about 18 px), dark blue glass `#0C2340` at about 70%, a thin rim `#4B86C8`, a soft blue glow. Inside, clean made-up product screens in Inter.
- **The ask bar.** A wide pill tilted a little in 3D, a bright blue border `#5FA8FF`, a strong glow, a small chip above it, a round button at the end.
- **The cursor.** Glossy, white to blue, with a glowing edge.
- **Chapter cards.** A pale stage `#F3F6FB` with pink haze in one corner and blue in the other, dotted circles, a dark number tile `#0E2A47` and a two-tone title.
- **Colour jobs.** Button blue `#3A9BFF` for buttons, switches that are on and glowing borders. Orange only in the small stars. The second word of a name fades pink `#F5A3A8` through lavender `#C9A8D8` to blue `#3E8BF0`. If I said yes to a site's brand, swap the blue for it and keep the navy dark.
- **Words are drawn in code.** Every word on screen is set in code.

### On-screen type (set in code)

- **Fonts:** Montserrat for names and chapter titles, Inter for anything inside the product. Both free on Google Fonts, both in `kit/fonts/`.
- **Product name:** Montserrat ExtraBold, about 175 px, tracking about -0.03 em, a metal white fill (white top and bottom, a cooler band through the middle).
- **Second word:** Montserrat ExtraBold, about 125 px, the pink-to-blue fade.
- **Chapter title:** Montserrat Bold, about 110 px, blue; chapter line about 75 px in ink `#0B1628`.
- **Product text:** Inter Regular to SemiBold, 20 to 40 px, white or pale blue on glass.

## Motion and pacing

- **Things fly in from the depth and land softly.** Heavy blur on the way in, none once settled, and the camera always drifts slowly in 3D. Settled words never shake.
- **Cards dock round a core:** two tilted rings circle a glowing product tile, running opposite ways. Three glass cards fly out of the depth, blurred, 0.25 seconds apart, settling in about 0.8 seconds. Dots of light run from each card into the core, then the core flashes and a ring of light spreads out.
- **The name:** a comet of light sweeps round in about 0.6 seconds. The name swings in from the side in 3D (about 60 degrees, blur about 16 px), letter by letter 0.03 seconds apart, in 0.45 to 0.55 seconds. The second word draws as a blue outline, fills, then the pink-to-blue fade wipes across it in about 0.9 seconds. Set the lockup a little off centre with the product tile above.
- **Type, then press:** the ask bar slides in with a light running along its top edge. The question types at about 30 letters a second. The cursor arrives, the button grows by half in 0.25 seconds, a flash on the press, then two rings spread out 0.1 seconds apart.
- **Light runs round the answer:** a one-line summary types, with the key numbers in white and blue. Empty glass cards rise 0.08 seconds apart; a bright line runs round each card's border in about 0.8 seconds; each fills with a title, a status word, a short note, a coloured edge and a bar, 0.1 seconds apart.
- **Chapter card:** a hard cut to the pale stage. The dark number tile drops in about 0.7 seconds and flips in 0.45 to show the number; the title rises beside it and a pink-to-blue sweep crosses it. Hold 2 to 3 seconds, then a hard cut back to the night.
- **Switches:** one glass panel with a few rows; a light runs round its rim, then each switch slides on in 0.2 seconds, 0.18 seconds apart, with a small ripple, and a pill rises with the result.
- **Between scenes:** the old scene pushes in and softens for 0.2 seconds while the next one comes up. Chapter cards are the only hard cuts.
- **Pacing:** open and close on the name. Each feature gets 5 to 18 seconds inside the product; a 2 to 3 second chapter card sits between features.

## Sound

Bright music with soft air under each move.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. Tell me which voice you are using when you show the script. Direct it as calm and sure.
- **Music:** bright electronic music, about 160 to 170 beats a minute, no vocals. Use `sounds/music.ogg` (40 seconds) unless I ask for a new one. With a voice, keep it about 14 dB quieter than the voice.
- **Sound effects:** about one strong hit every two seconds, most of them soft airy swishes under cards and cuts.

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Whoosh | Cards docking, the name swinging in, cuts | "A short soft airy swish, no tone" |
  | Press | The button press | "A soft clean interface select click" |
  | Toggle | Each switch turning on | "A tiny soft toggle click" |
  | Sparkle | The core's pulse and the name landing; the biggest one on the closing name | "A short bright glassy sparkle" |

- **Mix:** about -15 LUFS, true peak -1.5 dB or lower. Without a voice, effects sit 5 to 9 dB over the music; the closing sparkle is the loudest hit.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: the name in its ring, the product's parts docking round it, then for each of two to four features a chapter card and a scene inside the product (an ask, an answer, a switch), then the name again and the web address. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per shot: night or chapter; the words; what moves; the length; the sound. Save it as `storyboard.md`.
3. **Cost check.** This style needs no credits beyond the voice, if any. Say so, and give the voice cost if there is one.
4. **Screens.** Redraw each of my screenshots as a clean glass panel in Inter: the few rows, numbers and buttons that matter, nothing tiny.
5. **Sheet.** One frame per shot, rendered from the kit with my words, numbered, with three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Moves.** Adapt the pages in `kit/`: `hub`, `name`, `ask`, `cards`, `chapter`, `toggle`, `close`. Each draws one exact moment with `render(t)`; the timings are in arrays at the top. Look at a few stills of each before rendering all of it.
7. **Voice,** if there is one, in one take with word timings. Fit the holds to it.
8. **Render and join** with `cap.py` and `assemble.py`, as `kit/README.md` shows. Put the effects on the moves they belong to.
9. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do keep the background navy with one soft blue light behind whatever matters.
- Do bring the ring of light back whenever the name is on screen.
- Do let things fly in from the depth with blur and land softly.
- Do show the product as clean screens in Inter, with real numbers from me.
- Do put a short pale chapter card between features.
- Do keep orange for the small stars only.
- Don't fill the navy with many colours. One blue does the work.
- Don't paste real screenshots with tiny text. Redraw them as clean panels.
- Don't hold a chapter card for more than about 3 seconds.
- Don't use hard cuts inside a scene. The camera always drifts a little.
- Don't copy the example's product, screens, words or name. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/night-relay/) again and compare: every move in your video matches its clip there.
- Settled words don't shake or drift (see "Nothing ever shakes" in `playbook.md`), and nothing just appears: it flies in, draws or fades.
- The ring passes both behind and in front of the name.
- Product text reads at phone size.
- Orange appears only in the stars.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
