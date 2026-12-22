# Magenta Dawn video style

A product launch in two worlds. One is a sunrise sky above the clouds, where huge words land and a vehicle sails through with real weight. The other is a clean white stage with glossy app icons, glass cards and one tilted app screen. Good news is magenta and lime. When something goes wrong the whole picture turns cold or black, then the light comes back.

## At a glance

| | |
|---|---|
| **Good for** | Product launches, app promos and "old way, new way" stories, 30 to 75 seconds. |
| **Not good for** | Tutorials, talking-head videos and anything that needs long text on screen. |
| **Best audience** | Buyers and users of software, on a home page, LinkedIn or a launch post. |
| **Pros** | Feels big and cinematic from about five still pictures and two short clips. Every word and screen stays sharp because it is made in code. |
| **Cons** | Needs an image tool or good free sky photos. A vehicle that moves properly needs a video model. Works best with short words and one clear problem. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/magenta-dawn
```

Then open and look at every image in `styles/magenta-dawn/reference/` and pull a few frames from `styles/magenta-dawn/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/magenta-dawn/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Words, glass, icons, app panels and light | **Code: HTML and CSS in headless Chrome** (Playwright), starting from `kit/` | Required, free |
| Sky pictures, a close-up and the vehicle | **OpenArt** (Nano Banana 2) or another image tool: about five stills | Free sky photos (such as Unsplash) and a simple drawn vehicle |
| Making the vehicle move | **Kling 3.0** (through OpenArt), image to video: two 5 second clips, each started from a finished still | A still with a slow push in, and the vehicle parked in the cloud. Never slide a cut-out across the sky |
| Sound effects | The set in `sounds/`: whoosh, click. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Python with OpenCV, the Plus Jakarta Sans font (in `kit/fonts/`) | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop. Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, explainer, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), the one problem it fixes, three or four features, and 1 or 2 app screenshots (1600 px wide or more) | Brand colours, real figures for the cards |
| Explainer | None in the general vibe: the problem, the turn and the fix, told with icons and cards | A logo, 1 or 2 screenshots |
| Social short | None in the general vibe | A logo, one screenshot |

**General vibe (no screenshots):** an explainer or social short can use plain, unbranded cards and one simple made-up panel. Never show made-up figures as if they were real ones about my product. A promo always needs my real screens; redraw them as clean panels so the text stays sharp when the camera moves.

**Does not make:** product demo (only one or two screens, never a full flow), thought leadership or testimonial (no faces). Suggest a style from `styles/index.md` that does.

At stage 1, also ask me: **what is the vehicle?** Anything that can sail, fly or roll through a sky: a balloon, a paper plane, a kite, a train. It should suit the story. Suggest two if I have no idea.

## Reference images

The folder holds our own example made in this style, for a made-up staff rota app called "Orlowick". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (29 s, 16:9, with the style's music and sounds) | Watch it first, start to end. Pull a frame every half second to see how each move builds |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every still and shot you make against them |
| `reference/frames/` | Five frames of moves caught halfway | The target for the landing words, the dark room, the shrinking sky and the icon wheel |
| `kit/` | The code for all seven moves, with the pictures and boat clips | Start from this code. Change the words, pictures and panel; keep the timing and easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my story, my product and my vehicle, not our boats and rota app.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 and 4:5, keep the vehicle in the lower half and the words in the upper third, stack the cards, and show one icon at a time. Sizes below are for 1920x1080; scale them to the short side.
- **The sky.** A photographic sunrise above a sea of clouds: coral `#FF9C8A` at the horizon to dusk violet `#5B4A78` at the top. It opens and closes the film, and comes back once in the middle.
- **The vehicle** sits in the cloud, not on it: the cloud hides its lower edge, it throws up mist at the front and leaves a wake. One at the start, a fleet at the end.
- **The white stage.** Near-white `#FDFCFD` with a soft pink haze in one corner and a pale lime haze in the opposite one. One thing at a time, with a lot of white round it.
- **Icon tiles.** Rounded squares (corner about 29% of the width), a top-to-bottom gradient, a bright top edge, a soft shadow in the same colour, one simple white line icon. Magenta `#EC1C8E`, violet `#8B6CFF`, amber `#FFB92E`, blue `#2F63F2`.
- **Glass cards.** Clear, lightly blurred, with a white rim, over a close-up picture. White label and one big number.
- **App panel.** One screen, tilted in 3D, in a frame that runs from pink to lime.
- **The cold.** The same picture in cold blue-grey, with frost on the glass.
- **The dark room.** The whole stage drops to `#0C0209`, the panel to `#25061D`, and only the failing part glows red `#FF4560`.
- **Colour jobs.** Magenta marks the word that matters, the logo and the main button. Lime `#A2E01E` means good news or "it worked". Red means failed. If I said yes to a site's brand, swap the magenta for it and keep lime and red.
- **Words are never drawn by an image or video model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Plus Jakarta Sans (free, Google Fonts), bold, set tight (tracking about -0.045 em).
- **Words on the sky:** about 180 px, white, two or three words.
- **Product name:** ExtraBold, 225 to 320 px. White on the sky, magenta on white.
- **Line on white:** about 90 px, ink `#131114` with one magenta word, two to five words.
- **Cards:** numbers about 78 px, labels 32 to 44 px.

## Motion and pacing

- **Things land fast and settle.** Nothing fades in slowly, and settled words never move.
- **Open:** a line of light splits like an eyelid and the sky opens in about 0.6 seconds.
- **Words land:** each word drops from 7 times its size in about 0.45 seconds, hot pink `#FF4DF0` first, then cream, then white from left to right.
- **Words leave:** they blow away like smoke in about 0.9 seconds.
- **Vehicle:** slow and heavy. It lifts over each swell, dips, leans a little and leaves a wake. The camera stays still.
- **Good news turns cold:** three cards pop in 0.25 seconds apart and count up for about 1 second; a cold sweep crosses in 0.9 seconds; each card turns into a red icon and a two or three word problem, 0.3 seconds apart.
- **The dark room:** bright to dark in about 0.2 seconds, the camera moves in on the one red part, the gap fills in lime and daylight spreads out from it. Under 5 seconds in all.
- **The name:** lands from 6 times its size in about 0.5 seconds, on the biggest hit in the music. Behind it the sky shrinks to a rounded shape on white, icon tiles open along its lower edge 0.07 seconds apart, then the sky pours into a letter of the name.
- **Switch:** the cursor drags a thick 3D switch across, lime follows the knob, and a ring of pink dots bursts out as it clicks (0.6 seconds). The switch then shrinks into its place on a finished card.
- **Icon wheel:** the first icon drops from 5 times its size in 0.45 seconds; the wheel turns one place in 0.35 seconds and holds for about 0.6. The line icon draws itself as it arrives.
- **Words on white:** rise in one at a time, 0.1 seconds apart, with a sweep of magenta through each.
- **Between scenes:** the old scene pushes in and softens for 0.2 seconds while the next one comes up.
- **Pacing:** a new idea every 2 to 4 seconds. Over 75 seconds: about 12 on the sky (good news, then trouble), the name at about 12, then the white stage, one trip back to the sky, one dark moment, features one after another, and the last 6 on the sky.

## Sound

Music does most of the work. Our example has four soft effects in 29 seconds.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. Tell me which voice you are using when you show the script. Direct it as warm and sure, with a pause before the name.
- **Music:** energetic, 160 to 175 beats a minute (or half that), with one clear drop, no vocals. Use `sounds/music.ogg` (58 seconds, the drop is 14.5 seconds in) unless I ask for a new one. Start it so the drop lands with the name. With a voice, keep it about 14 dB quieter than the voice.
- **Sound effects:** four to eight in 30 seconds, soft and never pitched. No dings.

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Whoosh | The sky opening, words blowing away, the room going dark | "A short soft air swish, no tone" |
  | Click | The switch, a button pressed | "A soft dry plastic click, no tone" |

- **Mix:** about -15 LUFS, true peak -1.5 dB or lower. Effects sit 20 dB or more under the music's level.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: the good news (two or three words on the sky), what goes wrong (three short problems), the name, three or four features (two to five words each), the one dark moment and its fix, then a closing line, the name and the web address. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per shot: sky, white, cold or dark; the words; what moves; the length; the sound. Save it as `storyboard.md`.
3. **Cost check.** Count the stills and the video clips, give me the credits for each and the total, and wait. Do not spend any before I say yes.
4. **Stills.** Generate the skies empty, and the vehicle side-on, on a plain green background, facing right. Use this prompt for a sky, changing only the part in brackets:

   > Cinematic wide photograph from just above an endless sea of clouds at sunrise, [LAYOUT, e.g. a river of low cloud between two tall cloud banks], coral and pink light at the horizon, dusk violet above, soft detail, clean empty sky in the upper half. No text, no people, no aircraft.

5. **Place the vehicle.** Cut it out and put it into the sky with `kit/place.py`, so the cloud hides its lower edge. This finished still is a storyboard frame and the first frame of the clip.
6. **Sheet.** One frame per shot, numbered, with the words set in code, and three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

7. **Vehicle clips.** Send each finished still to the video model as the first frame. Use this prompt, changing the parts in brackets:

   > Locked-off static camera, no zoom, no pan. [VEHICLE] moves steadily from left to right through a sea of clouds at sunrise. The clouds behave like slow heavy water: a long soft swell rolls through them, the front lifts over each swell and dips into the next, pushing up a curl of mist, and a wake of torn cloud trails behind and slowly closes. The lower edge sits in the cloud. It leans and rolls slowly with real weight. Calm, realistic physics, photorealistic, golden pink light. The sun and the horizon stay fixed. No text, no people.

   Turn each clip into numbered 30 fps frames as `kit/README.md` shows. Start the scene a second into the clip, when the vehicle is already moving.
8. **Moves.** Adapt the pages in `kit/`: `dawn`, `becalm`, `flip`, `frame`, `switch`, `tiles`, `close`. Each draws one exact moment with `render(t)`; the timings are in arrays at the top. Look at a few stills of each before rendering all of it.
9. **Voice,** if there is one, in one take with word timings. Fit the holds to it.
10. **Render and join** with `cap.py` and `assemble.py`. Line the drop up with the name, then add the few effects.
11. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do pick one vehicle for the story and bring it back at the end.
- Do make the vehicle move with the clouds: it rises, dips and leaves a wake.
- Do land the product name on the biggest hit in the music.
- Do show one icon, one card or one panel at a time, with lots of white round it.
- Do let one word per line be magenta.
- Do turn the whole room dark for a problem, then fix it in lime.
- Don't slide a flat cut-out across a still sky.
- Don't put long sentences on the sky. Two or three words is enough.
- Don't put lime on words or buttons that aren't good news.
- Don't fade things in slowly. They land fast and settle.
- Don't stay in the dark for more than about five seconds.
- Don't copy the example's boats, app, words or name. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/magenta-dawn/) again and compare: every move in your video matches its clip there.
- The vehicle rises, dips and leaves a wake, its shape never melts or changes, and no frame repeats or jumps (compare each frame with the one before).
- The name lands on the drop, to the frame.
- Settled words don't shake or drift (see "Nothing ever shakes" in `playbook.md`).
- White words on the sky read at phone size, and no word covers the vehicle.
- Lime appears only on good news, red only on what failed.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
