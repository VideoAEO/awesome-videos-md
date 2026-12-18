# Constellation Studio video style

A moody creator explainer. A presenter talks to camera from a dark home studio lit by neon strips, and every idea cuts to a near-black stage with a deep violet glow rising from one corner: a glowing purple sphere full of star points stands for "the system", grids of violet squares stand for audiences, and short white lines of text write on beside it. It suits a YouTube explainer that makes an invisible system (an algorithm, a funnel, a market) feel concrete.

## At a glance

| | |
|---|---|
| **Good for** | Explainers and tutorials that break a system or process into parts (how an algorithm works, how a funnel fills, why something spreads). Thought-leadership talks. 8 to 20 minute YouTube videos and cut-downs. |
| **Not good for** | Product demos and promos that must show real screens in detail, bright or playful brands, testimonials. |
| **Best audience** | Creators, marketers and founders on YouTube who like a sleek, techy, late-night look. |
| **Pros** | One simple visual idea (the glowing sphere) carries a whole video. The dark violet look feels premium and consistent. Every graphic is drawn in code, so changes are cheap. |
| **Cons** | Needs the presenter for most of its warmth (HeyGen cost). Long talking stretches need good writing. Dark stages look muddy if the export is over-compressed. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/constellation-studio
```

Then open and look at every image in `styles/constellation-studio/reference/` and pull a few frames from `styles/constellation-studio/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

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
| Graphics and every word | **Code: HTML, CSS and canvas in headless Chrome** (Playwright), for the violet stage, the glowing sphere with star points, square grids, number panels and write-on text, rendered as frames or transparent layers | Required, free |
| Compositing and glow | **Code: Python with Pillow and NumPy** (or ffmpeg filters) for the bloom on the sphere and the presenter picture-in-picture | Required, free |
| The studio set behind the presenter | Your HeyGen twin's own background, or a dark room with coloured LED strips | Any dark, warm room; the graphics carry the style |
| Presenter face | **HeyGen** Avatar 6 at 1080p: my own digital twin, for the face share I picked in stage 1 | Leave the face out and run the overlays full screen over a still of the set, or film yourself. The video loses the talking-to-camera trust the style is built on |
| Sound effects | The set in `sounds/`: sweep, orb, pop, tick. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, ElevenLabs voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed, with word timings. If HeyGen renders the face, give it this same audio so the lips match | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Poppins and Inter (free, Google Fonts) | Free |

Only Claude and the free tools are required. HeyGen is the one paid tool that matters most here, because the face is the point of the style; everything else has a free route.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** explainer (including tutorials), thought leadership, social short.

| Type | Required assets (how many, what size) | Optional assets |
|---|---|---|
| Explainer | None. Every graphic is drawn in code | A logo for the end card; my own screenshots if a step must show a real screen (they sit on a dark card with a violet edge) |
| Thought leadership | None | Logo; one or two numbers I want to show, with their source |
| Social short | None | Logo |

**General vibe (no screenshots):** Every type here already needs no screenshots. Social posts and app cards that appear in the reel are made-up, unbranded cards drawn in code (a grey thumbnail block, two placeholder lines).

**Presenter:** Face share choices: about 10%, about 20% (recommended: start, middle and end), about 30%, or the whole video. Rendered with HeyGen Avatar 6 at 1080p, the most expensive part of the video: check the current per-minute price with HeyGen before rendering and give the rough cost of each choice (the face share times the video length). The presenter sits centred, from the chest up, in a dark studio with coloured light strips behind; the hook opens on the face and returns to it between every graphic beat. A second form shows the face small in a rounded card in the lower left while a list fills the rest. This style is not screen-share heavy.

**Does not make:** Promo, product demo and testimonial (it explains a system with abstract graphics; it does not show a product or a customer). Suggest a style from `styles/index.md` that does.

## Reference images

This style was added from a creator's long YouTube explainer. Nothing in this folder was made with the prompt yet: the example is a 45 second reel cut from the inspiration video (its first 20 seconds, then one moment per editing move).

| Folder | What is in it | How to use it |
|---|---|---|
| `examples/preview.mp4` | A 45 second reel of the inspiration video, 16:9, 720p, with its own voice and sound: the hook (0 to 20 s), the sphere linking an avatar to social cards, the sample-group grid filling, the presenter beside a numbered step panel, a numbered list writing on, and the face small beside a list of five | Watch it first, start to end. It is the source of truth for the look, the layouts and the pacing. Copy how it is edited, never what it says |
| `examples/keyframes/` | Six frames from the reel, one per moment (`01` to `06` at 2, 12, 23, 29, 35 and 41 s) | Check every still and shot you make against them |
| `reference/frames/` | Four more finished frames with words on screen (at 6, 17, 26 and 38 s of the reel) | The target for type size, colours, where words sit and how little text there is |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

**Copy the look, not the content.** Every frame here comes from another creator's video. Never put them, their words, their logo, their face or their set in a video: build your own graphics in this style and use my own face.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 (1080x1920) the presenter fills the frame and graphic beats stack vertically: the sphere in the top half, the words under it. For 4:5 (1080x1350), crop the 16:9 layout to the middle and keep the sphere at about 45 percent of the width.
- **Presenter shots.** A dark room, warm practical lamps, coloured LED strips (cyan and amber) on shelves behind. The person sits centred, chest up, with a microphone on an arm. Eyes to lens.
- **The stage.** Near-black `#0E0B12` with a big soft violet glow rising from the bottom right corner (`#4F1A9D` fading to `#291050` then to black). Always a gradient, never a flat fill.
- **The sphere.** The hero object: a dark glass ball about 30 to 45 percent of the frame height, with a glowing lilac rim (`#D8A8F8` to `#B46CFF`), a soft magenta bloom around it, and five to eight white star points inside joined by faint lines. It stands for the system being explained. It can sit centre, slide to the side, or be cut by the frame edge.
- **Nodes and links.** A round lilac avatar badge (`#C9A6F5` with a white person icon) on the left, a thin white line linking it to the sphere, and stacks of small cards on the right. Labels are small white text with dashed white boxes for "zones".
- **Grids.** Audiences are grids of rounded violet squares (`#7B4FD6` filled, `#2A1F45` empty) that light up a few at a time, with a small label above ("Users: 100M").
- **Panels.** A title in white with a thin underline, then numbered items: a small rounded violet square with a white number, a bold white line and a dimmer grey line under it. On a list beat the panel takes the right two thirds and the presenter shows in a rounded card on the left, or the whole frame is the stage.
- **Hook type.** The video title in huge white bold capitals (about 160 px) sitting behind the presenter's head: the person is cut out so the word passes behind them.
- **Colours.** Black, violet, lilac and white only. No second accent colour.

### On-screen type (set in code)

- **Fonts:** Poppins Bold or ExtraBold for the hook title and big list headings; Inter for labels and body lines.
- **Sizes (1920x1080):** hook title about 140 to 170 px capitals; panel titles about 40 px Bold with a 2 px underline; list lines about 30 px SemiBold white, sub-lines about 22 px in `#B9A9D6`; labels about 20 px.
- **Write-on:** short lines type on left to right at about 25 characters a second, with the words in a soft gradient (white to lilac) as they arrive. One key word may be lilac.
- Never more than about twelve words on screen at once outside a list.

## Motion and pacing

- **Face, then graphic, then face.** The presenter talks for 10 to 30 seconds, cuts to a graphic beat of 5 to 20 seconds, then back. A graphic beat is one idea with one or two builds.
- **Builds, not cuts.** Inside a graphic beat things build on a slow drift: the sphere fades and scales up from 90 to 100 percent, the link line draws across, cards slide in from the edge, grid squares light up in a wave, list items arrive one by one on the spoken word.
- **Camera.** A slow push (about 3 percent over a beat) on graphic stages. Presenter shots are locked off, sometimes with a punch-in from wide to close on a key line.
- **Transitions.** Hard cuts between face and stage. Inside the hook, a fast montage of small social cards and the sphere zooming through them.

**What the reel in `examples/preview.mp4` shows** (the first 20 seconds of the source, then one moment per editing move):

| Reel time | Move |
|---|---|
| 0 to 2.5 s | Presenter talks; the title writes on in huge white capitals behind his head |
| 2.5 to 9 s | Montage: small video cards around the glowing sphere, labels "More views" and "Less effort", a line of text writing on beside the sphere |
| 9 to 13 s | Back to the presenter in the studio |
| 13 to 20 s | Black stage: the sphere rises in, short lines write on beside it and the sphere slides off the edge |
| 20 to 25 s | Avatar badge, link line and sphere, with cards stacked on the right |
| 25 to 30 s | "Initial Sample Test Group": a small grid grows into a big grid of violet squares |
| 30 to 35 s | Presenter in a card on the left, a two-step panel writing on to the right |
| 35 to 40 s | A list heading on the left, numbered items arriving on the right |
| 40 to 45 s | The face small in the lower left under a heading, a list of five cards on the right |

The full inspiration video is 17 minutes; scene detection finds a hard cut about every 19 seconds, because most change happens as builds inside a shot rather than cuts. Speaking pace was not measured (no transcript in the cloud); aim for a lively 160 to 175 words a minute.

## Sound

- **Voice:** ElevenLabs voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed. Confident, conversational, a little fast. Pause briefly before each graphic beat so the build has room.
- **Music:** `sounds/music.ogg`. A slow, dark synth bed ("Calm Ambient 2"). In the inspiration the music is quiet under the voice and lifts in the hook; keep it about 20 LU under the voice and let it rise 4 to 6 dB on graphic beats with no speech.
- **Sound effects:** small and sparse. A presenter style lives on the voice; effects only mark a graphic arriving or a scene change, never every word.

| File | What it is for | Level | Prompt for a custom ElevenLabs version |
|---|---|---|---|
| `sweep.ogg` | Cut from the face to a graphic stage, the sphere sliding off | about 18 dB under the voice | "short dark synth sweep down, 0.4 s" |
| `orb.ogg` | The sphere appearing or lighting up | about 18 dB under | "soft synth shimmer swell, glassy, 0.5 s" |
| `pop.ogg` | A card, badge or list item popping in | about 20 dB under | "tiny digital pop, soft, 0.2 s" |
| `tick.ogg` | Grid squares lighting up, text writing on (one tick per item, not per letter) | about 22 dB under | "very short soft UI tick" |

The sources and licences are in `sounds/README.md`. All are public domain (CC0) and none is shared with another style.

## Build steps

### Stage 2: the script (text only)

1. Write it as one person talking to camera: short spoken sentences, "you" and "I", one idea per paragraph. Mark each line as FACE (the presenter on camera) or a graphic beat (say which beat from "Look"), keeping the FACE share I picked in stage 1.
2. Open on the face with a strange claim, then the title. Within 20 seconds show the sphere for the first time and name the system it stands for.
3. Plan one graphic beat for every new part of the system: the sphere and its links, a grid for an audience, a numbered panel for steps, a list for tips. Keep each beat to one idea.

Then stop and wait for my yes.

### Stage 4: the storyboard

1. List every shot with its line, its type (FACE, sphere, grid, panel, list, hook) and its length.
2. Draw one still per graphic beat in HTML and canvas at full size (the stage, the sphere with bloom, the real words) and one placeholder frame per face shot (a grey silhouette in a dark room).
3. Compare every still with `examples/keyframes/` and `reference/frames/`: the glow must come from a corner, the sphere rim must glow lilac, the text must be small and white.
4. Lay the stills out as a numbered sheet with the line under each and the HeyGen cost for the face share.

Then stop and wait for my yes.

### Stage 6: the final video

1. Make the voice-over with Bill and get word timings.
2. Render the face spots with HeyGen from the same audio, cut at the exact line boundaries.
3. Render every graphic beat as frames in headless Chrome at 30 fps, timing each build to the spoken word.
4. For the hook title, cut the presenter out (HeyGen with a transparent or green background, or a matte) and set the title between the background and the person.
5. Edit face and graphics together with hard cuts, add the sounds at the levels above and the music bed, and encode H.264 at a high bitrate so the dark gradients don't band (CRF 16 or lower).
6. Watch it through once at full size before handing it over.

## Do's and don'ts

- Do keep one hero object (the sphere) all video long so it becomes the system.
- Do let the glow come from one corner and keep the rest near black.
- Don't add a second accent colour or a bright background.
- Don't put long sentences on screen; the presenter says them.
- Don't copy the inspiration's set, face, words or title.

## Checks

- The first face spot is in the first 15 seconds, and the face leaves the moment its line ends.
- Every graphic beat shows one idea and has a build on the spoken word.
- No banding in the violet gradients at full size.
- Face share matches what I picked.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
