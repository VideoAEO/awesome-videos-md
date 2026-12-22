# Cinder Glass video style

A launch style for software that works in the background. Most of it happens in the dark: a thick glass ring lit cold on one side and ember on the other, a small glass orb with two eyes that watches things arrive, and chips that glow ember at the edges. Short lines blur in one word at a time. Between the dark scenes, a light, frosted app screen swings in on a tilt and a cursor shows one thing.

## At a glance

| | |
|---|---|
| **Good for** | Launch films for software that works behind the scenes: platforms, AI tools, developer products. 25 to 60 seconds. |
| **Not good for** | Playful consumer apps, tutorials and talking-head videos. |
| **Best audience** | Technical buyers and teams, on a launch post, a home page or LinkedIn. |
| **Pros** | Looks premium and calm, and everything is drawn in code, so it needs no image or video tool and every word stays sharp. |
| **Cons** | Dark and serious by nature. Needs short lines and one clear idea per scene. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/cinder-glass
```

Then open and look at every image in `styles/cinder-glass/reference/` and pull a few frames from `styles/cinder-glass/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/cinder-glass/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Glass ring, orb, glow and glass fins | **Code: HTML canvas in headless Chrome** (Playwright), starting from `kit/` | Required, free |
| Words, chips, glass tiles and app screens | **Code: HTML and CSS in headless Chrome**, starting from `kit/` | Required, free |
| Sound effects | The set in `sounds/`: soft whoosh, tick. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Python with OpenCV, the Inter font (in `kit/fonts/`) | Free |

No image or video model is needed: every shape in this style is drawn in code. Only Claude and the free tools are required. Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, explainer, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, what it does in one line, three or four features, and 2 or 3 app screenshots (1600 px wide or more) | A logo (SVG, or PNG 1000 px wide or more), brand colours, real figures |
| Explainer | None in the general vibe: the steps are told with chips, threads and one big number | A logo, 1 or 2 screenshots |
| Social short | None in the general vibe | A logo, one screenshot |

**General vibe (no screenshots):** an explainer or social short can use one simple made-up light screen. Never show made-up figures as if they were real ones about my product. A promo always needs my real screens; redraw them as clean light panels so the text stays sharp while the screen swings.

**Does not make:** product demo (one or two screens, never a full flow), thought leadership or testimonial (no faces). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up drone delivery app called "Brayloft". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (26 s, 16:9, with the style's music and sounds) | Watch it first, start to end. Pull a frame every half second to see how each move builds |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moves caught halfway | The target for a word blurring in, a chip landing, the tilted floor, the tile wave, the screen swinging and the name writing on |
| `kit/` | The code for all seven moves | Start from this code. Change the words, chips and screen; keep the light, timing and easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my story and my product, not our drones and app.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 and 4:5, put the ring and orb in the upper half, stack the chips in one column and show the app screen at a smaller tilt. Sizes below are for 1920x1080; scale them to the short side.
- **The dark stage.** Near-black `#020306`, with a soft navy pool `#0A1A2C` in one top corner and an ember pool `#FF4A0A` low in the opposite corner. About half the film sits here.
- **Glass.** Every glass shape is lit from two sides: cold blue `#48C4FF` to ice white `#EAF6FF` on one side, ember `#FF4A0A` on the other, with a soft bloom. The inside stays dark with a faint ember glow.
- **The ring.** A thick glass ring, so big it runs off the edges of the frame (its thickness about a seventh of its radius). The light travels slowly round it.
- **The orb.** A small glass ring with a dark middle and two white pill eyes. It blinks every 1 to 1.5 seconds, looks at what just arrived, and comes back at the end as the logo mark.
- **Chips.** Dark `#0E0B0B` rounded boxes (radius 9 px at 720p) with an ember border at 30% and an ember label with a line icon. Joined by thin lit ember threads.
- **Glass tiles.** Frosted squares with a white rim, a small ember icon and a white label, hinged from the top edge.
- **The light screens.** Warm white `#FBF8F6` with a peach haze `#FFE2CC` behind, tilted in 3D. Dark text, one ember number, green `#2E9E5B` only for "live" or "done".
- **Glass fins.** Tall ember glass slats running back into the dark, each with a cold rim on one side.
- **Colour jobs.** Ember `#FF6A1A` marks the one word, number or button that matters. Cold blue is only light on glass. If I said yes to a site's brand, swap ember for a warm brand colour; a cool brand colour takes the cold side instead and ember stays.
- **Words are drawn in code.** Every word on screen is set in HTML.

### On-screen type (set in code)

- **Font:** Inter (free, Google Fonts; included in `kit/fonts/`), letter spacing about -0.02 em.
- **Lines on the dark:** Medium, about 80 px, ice white, five words or fewer, one ember word.
- **Product name:** SemiBold, about 145 px, written on letter by letter while a band of cyan, white and ember light runs through it.
- **Big number:** SemiBold, about 200 px, white, counts up, with a short ember line under it.
- **Chip labels:** Medium, about 27 px, ember.
- **App screen text:** 20 to 40 px, dark on warm white.

## Motion and pacing

- **Nothing snaps in.** Everything blurs in and settles, and settled words never move.
- **Words:** each word blurs in over about 0.25 seconds (blur 9 px to 0), its letters closing up from wide spacing, 0.3 to 0.4 seconds apart.
- **Ring:** its light turns the whole time; at the end it tips flat and sinks (about 1 second).
- **Chips:** each lands from a blur in 0.3 seconds, 0.75 seconds apart. A small spot of ember light runs once round its edge, and a lit thread grows in 0.25 seconds to join it to the last one.
- **Tilted floor:** one chip sharpens in the middle, then threads burst out to more chips, a new one every 0.1 seconds or less. The floor turns slowly as the camera pulls back. Far chips stay soft.
- **Glass tiles:** each swings down from flat in about 0.3 seconds, 0.07 seconds apart, in a diagonal wave from the top corner. A big number counts up beside them in about 1 second. At about 1.9 seconds the number blurs out, the tiles flip away and a new set swings in.
- **App screen:** swings from a steep angle to almost flat in about 2.3 seconds. Lines draw in 0.3 seconds apart, a number counts up in about 1.2 seconds, list rows drop in 0.2 seconds apart, then the cursor glides to one thing and a small dark label pops up.
- **Rules scene:** glass fins run back into the dark while a wave of light passes along them; a line's last word sits in a frosted pill that grows from a thin line; a light card rises in front and the cursor drags one setting; the fins settle and dim.
- **Close:** the orb returns, blinks, shrinks into the logo mark, and the name writes on beside it, 0.06 seconds a letter, with the light band. A pill with the web address grows in under it.
- **Between scenes:** a blur dissolve, about 0.2 seconds.
- **Pacing:** a new idea every 1 to 6 seconds; dark, then light, then dark. Over 30 seconds: a line in the ring, two or three dark scenes, one light screen, one more dark scene, then the close.

## Sound

The music carries it. Our example has ten soft effects in 26 seconds, most of them in the first 12.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. Tell me which voice you are using when you show the script. Direct it as calm and sure.
- **Music:** calm electronic, about 60 to 80 beats a minute, no vocals. Use `sounds/music.ogg` (75 seconds) unless I ask for a new one. Fade it in over 0.6 seconds and out over the last 1.8. With a voice, keep it about 14 dB quieter than the voice and drop most of the whooshes.
- **Sound effects:** soft and never pitched. No dings.

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Whoosh | A line blurring in, a set of chips or tiles arriving, the close | "A short soft airy whoosh, no tone" |
  | Tick | The cursor clicking, a setting being dragged | "A soft dry tick, no tone" |

- **Mix:** about -16 LUFS, true peak -1.5 dB or lower. Effects sit about 20 dB under the music's level (the gains are in `kit/assemble.py`).

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: one problem line in the ring (two short lines, five words or fewer each), the steps as three or four chips, one big number, one light screen that shows the product working, one "set it once" moment, then the name and the web address. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per shot: dark or light; the move from `kit/`; the words; the length; the sound. Save it as `storyboard.md`.
3. **Cost check.** This style needs no credits beyond a voice, if I asked for one. Say so, and give the voice's cost.
4. **Sheet.** Change the words in the move pages and render one frame per shot (`python3 cap.py <move> <seconds> check <frame>`), numbered, with three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Moves.** Adapt the pages in `kit/`: `lens`, `crew`, `branch`, `stack`, `screen`, `ground`, `close`. Each draws one exact moment with `render(t)`; the timings are in arrays at the top. Redraw my screenshots as a clean light panel inside `screen.html`. Look at a few frames of each before rendering all of it.
6. **Voice,** if there is one, in one take with word timings. Fit each move's holds to it.
7. **Render and join** with `cap.py` and `assemble.py` (see `kit/README.md`). Put each whoosh on the frame where its word or set lands.
8. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do light every glass shape from two sides: cold on one, ember on the other.
- Do bring in each word from a blur, with its letters closing up.
- Do keep one idea per scene: one line, one chain, one screen.
- Do use the orb as a guide and bring it back at the end as the mark.
- Do tilt the app screens and let them swing flat slowly.
- Do mark the key word, number or button in ember. Green is only for live or done.
- Don't hard-cut or snap things in. Everything blurs in and settles.
- Don't add another strong warm colour. Ember is the only accent.
- Don't fill the dark scenes with app screens. Save real screens for the light scenes.
- Don't put a long sentence on screen. Five words or fewer at a time.
- Don't copy the example's drones, app, words or name. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/cinder-glass/) again and compare: every move in your video matches its clip there.
- Every glass shape has its cold side and its ember side, and the ring runs off the frame.
- Settled words don't shake or drift (see "Nothing ever shakes" in `playbook.md`).
- Ember appears only on the one thing that matters in each scene; green only on live or done.
- Lines read at phone size: five words or fewer, white on the dark.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
