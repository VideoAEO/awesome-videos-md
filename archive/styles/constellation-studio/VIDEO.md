# Constellation Studio video style

A face-led YouTube explainer. A presenter talks to camera from a dark home studio lit by cyan and amber strips, and every new idea cuts to a near-black stage with a deep violet glow rising from one corner. One hero object carries the whole video: a dark glass sphere with a glowing violet-to-pink edge and a mesh of star points inside, standing for "the system" being explained. Around it, the ideas build up as small, calm graphics: a white bracket to label chips, grids of violet squares for audiences, numbered panels for steps, tip cards beside a small face card. Long videos (8 to 20 minutes), split into numbered chapters, with the face on screen about half the time.

> **Credit.** This style is inspired by [How Social Media Algorithms Actually Work (And How to Beat Them)](https://www.youtube.com/watch?v=8cQidXgtGmU) by Kallaway. All credit for the original video goes to them. This file describes the editing style in our own words. It is not a 1:1 copy of that video, and videos made with it won't be either.



## At a glance

| | |
|---|---|
| **Good for** | Long explainers and tutorials that break an invisible system into parts (how an algorithm ranks, how a funnel fills, how a market moves). Thought-leadership talks with a framework. 8 to 20 minute YouTube videos, and face-led cut-downs from them. |
| **Not good for** | Product demos and promos that must show real screens in detail, bright or playful brands, testimonials, short ads with no presenter. |
| **Best audience** | Creators, marketers and founders on YouTube who like a sleek, techy, late-night look and trust a person explaining things. |
| **Shape** | Made for 16:9 (1920x1080). 9:16 and 4:5 work for cut-downs (see "Look"). |
| **Pros** | One visual idea (the glowing sphere) holds a 15 minute video together. The dark violet look feels premium and stays consistent. Every graphic is code from `kit/`, so changes are cheap and nothing needs image credits. You choose how much face to pay for. |
| **Cons** | The face is the costly part (HeyGen per minute), and the style is built around it. Long talking stretches need a strong script. Dark gradients band if the export is over-compressed. |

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
| Every graphic and every word | **Code: Python with Pillow and NumPy, using `kit/constellation.py`**: the violet stage, the sphere with its star mesh and bloom, brackets, label chips, dashed zones, square grids, step panels, block lists, tip cards, chapter cards, the recap menu, the question card, the name pill and the hook title. Exact, sharp text and calm glows are what code does best (top-level `tools.md`, "Code") | Required, free |
| Presenter face | **HeyGen** Avatar 6 at 1080p: my own digital twin, for the face amount I picked in stage 1 (see "Presenter") | Leave the face out and run the graphic beats back to back with a placeholder still between chapters, or film yourself in a dark room. The video loses the trust and warmth the style is built on |
| Cut-out for the hook title | HeyGen with a green or transparent background for the hook spots, keyed with ffmpeg (`chromakey`) | A person-segmentation model (rembg, free) on the HeyGen frames |
| Real screens (optional) | My own screenshots or recordings, set on a white card by `screen_card()` | Skip; draw the idea with the kit instead |
| Sound effects | The set in `sounds/`: sweep, orb, pop, tick. Included, CC0 | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`, a slow dark synth bed. Included, CC0 | Already included |
| Voice | **ElevenLabs**, library voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed, with word timings. Give HeyGen this same audio so the lips match | Record the script yourself, or any text-to-speech. Claude gets word timings with Whisper |
| Mix and assembly | ffmpeg, `kit/mix.py`; fonts Poppins and Inter (free, Google Fonts) | Free |

Only Claude and the free tools are required. HeyGen is the one paid tool that matters, because the face is the point of the style; everything else has a free route.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** explainer (including tutorials), thought leadership, social short (a face-led cut-down of a longer video).

| Type | Required assets (how many, what size) | Optional assets |
|---|---|---|
| Explainer | None. Every graphic is drawn in code | A logo for the end name pill; up to 6 of my own screenshots (at least 1600 px wide) if a step must show a real screen; numbers I want shown, with their source |
| Thought leadership | None | Logo; one to three numbers with their source |
| Social short | None | Logo |

**General vibe (no screenshots):** every type here works with no screenshots. Where a step would show an app, draw a made-up unbranded card in the kit's look (a dark card, grey blocks, plain labels) or a topic card with a big lilac glyph. Never a real product's name or logo unless it is mine.

**Presenter:** This is a face-led style: the inspiration shows the presenter about 55% of the time, in long talking stretches between graphic beats. The face is the most expensive part, so the amount is my choice. For this style, offer these four choices in place of the general ones in "Start here" (the playbook says the style's Presenter section sets the choices):

| Face amount | Share | Where the face goes | Rough HeyGen minutes for a 12 minute video |
|---|---|---|---|
| Light | about 20% (recommended) | The hook (first 15 to 20 seconds), the first line of each chapter, and the close | about 2.5 |
| Medium | about 35% | Light, plus the face card beside every "tips" list and one short return in the middle of each chapter | about 4 |
| Heavy | about 55%, like the inspiration | The face carries the talk; graphics only for each new part of the system | about 6.5 |
| All | 100% | The face the whole time; graphics as overlays and cards over it (question card, caption line, hook words) | 12 |

Check the current per-minute price with HeyGen (`get_video_model_costs`) and give me the cost of each choice for my length before I pick. Never render more face than I picked. With less face, the graphic beats run longer: keep each one building on the spoken words, never a still.

Face forms: (1) the main shot, centred, chest up, microphone on an arm, in a dark room with cyan and amber light strips; (2) the hook form, the same shot with a huge title between the set and the person; (3) the face small in a rounded card on the left while tip cards stack on the right; (4) the presenter in the left third while a step panel builds on the right; (5) the face with a frosted question card or a short caption line over it. Forms 3 and 4 count toward the face share. This style is not screen-share heavy.

**Does not make:** promo, product demo and testimonial (it explains a system with abstract graphics; it does not show a product or a customer). Suggest a style from `styles/index.md` that does.

## Reference images

This style was added from a creator's 17 minute YouTube explainer. Nothing in this folder was made with the prompt yet: the example is a 45 second reel cut from the inspiration, and the reference frames come from across the whole video, because a face-led style's key moves are spread over the full length, not bunched at the start.

| Folder | What is in it | How to use it |
|---|---|---|
| `examples/preview.mp4` | A 45 second reel of the inspiration, 16:9, 720p, with its own voice and sound: the hook (0 to 20 s), then the sphere linking an avatar to cards, the sample grid filling, the presenter beside a step panel, a numbered list writing on, the face small beside a list of five | Watch it first, start to end, for pacing and the builds. Copy how it is edited, never what it says |
| `examples/keyframes/` | Six frames from the reel (at 2, 12, 23, 29, 35 and 41 s) | Quick look at the opening moves |
| `reference/frames/` | Fifteen frames from across the full video, one per editing move, listed in `reference/README.md` (hook title, chapter card, branch diagram, plain presenter shot, grid, step panel, question card, mid-video hook word, topic cards, block list, screen card, face-card list, recap menu, sphere close-up) | The target for every move. Compare each still you make with the frame for its move |
| `kit/stills/` | The same moves drawn by the kit, with made-up words | What your code should look like before you change anything |

The video in `examples/preview.mp4` and the frames in `reference/frames/` are the source of truth. Where a still you make and a reference frame differ, go by the frame.

**Copy the look, not the content.** Every frame here comes from another creator's video. Never put them, their words, their title, their face, their set or their sponsor in a video: build your own graphics with the kit and use my own face.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 (1080x1920): the presenter fills the frame, cropped chest up; graphic beats stack, the sphere in the top half and the words under it, at the same font sizes. For 4:5 (1080x1350): crop the 16:9 layout to its middle; the sphere about 45% of the width; lists become one column under the heading. The kit scales every size from the frame width, so pass the real size.
- **Presenter shots.** A dark room with warm practical lamps, framed photos on the wall, shelves on the right lit by vertical cyan LED strips and one amber tube light behind the shoulder. The person is centred, chest up, a black microphone on an arm in front, eyes to lens. Dark clothes so the face is the brightest thing. Locked off; no camera moves except the odd punch-in.
- **The stage.** Near-black `#0B0B0D` with a big soft violet glow rising from one corner, usually bottom right (`#4C1C96` at its brightest, through `#2B1152`, to black by the middle of the frame). On chapter cards and the recap menu the glow sits bottom centre under the sphere. Always a gradient with a little grain, never a flat fill. `stage()` draws it.
- **The sphere.** The hero object, in almost every graphic beat. A dark glass ball: near-black core, a wide inner glow towards the edge (violet `#6E2DBE` on the upper left turning hot pink `#EB46B9` on the lower right, as if lit by the stage glow), a thin pale rim, a soft magenta bloom outside (`#801863`). Inside: five to eight white star points with soft halos, each joined to its nearest two by thin white lines (a loose mesh). It turns slowly. Sizes: about 50% of the frame height on its own, 25% beside other parts, or half-hidden at the bottom edge on chapter cards. `sphere()` draws it.
- **Branches.** From the sphere, a thin white bracket (stub, spine, stubs) to two to four label chips: dark rounded cards with a lilac icon square, a small grey line ("Reading the") and a bold white line ("spoken words"). After the chips, another stub to a dashed white zone box holding what is being analysed (a blurred card, a word). `branch()`, `label_chip()`, `dashed_box()`.
- **Grids.** Audiences are grids of rounded squares inside a dark rounded panel: lit `#8746EC` with a soft glow, empty `#29194A`. A centred bold title above ("First Test Audience"), a grey label with a big lilac number at each top corner ("Readers: 40K", "Sample size: 300"). A second form shows small 3x3 blocks under topic cards. `square_grid()`, `stat_label()`, `topic_card()`.
- **Step panel.** Presenter in the left third, the stage on the right two thirds: a bold white title with a thin lilac underline, then numbered steps, each a lilac circle with a white number, a bold white line and a grey line under it. `step_panel()`.
- **Block list.** A big left heading in Poppins Bold over four lines ("4 Ways / to hold / attention / longer"), numbered rows on the right (lilac number square, bold line, grey line). On the recap, rows turn into solid lilac blocks with white numbers. `block_list()`.
- **Tip cards.** "5 THINGS" in huge capitals top left with a lilac sub-line, the face small in a rounded card under it, dark tip cards stacking on the right: a small round avatar icon, "Title • No. 1" in bold, a grey line under. `tip_cards()`, `face_card()`.
- **Chapter card.** "- 2 -" small, a two-line title in Poppins Bold centred above the middle, the sphere's top half rising from the bottom edge. `chapter_card()`. The recap menu stacks the chapter titles, the current one bright and bigger, with a lilac play triangle on the left: `chapter_menu()`.
- **Over the face.** A frosted dark card with a lilac "Question:" label and one white line, the background softened behind it (`question_card()`); a short grey caption line low on the left for a key phrase (`caption_line()`); a navy name pill with a small avatar at the bottom centre near the end (`lower_third()`).
- **Hook title.** One or two huge white capitals words (about 170 px at 1080p, Poppins ExtraBold or Bold) between the set and the presenter, so the head cuts the word. Used for the video title at 0:00 and again as a section word when a big idea starts mid-video. `hook_title()` with a cut-out of the presenter.
- **Real screens.** Rare. A screenshot on a white rounded card floating over a strong violet glow at the bottom. `screen_card()`.
- **Colours.** Black, violet, lilac `#C9A6F5`, a touch of pink in the sphere, white, and grey `#B9A9D6` for sub-lines. No second accent colour, no bright backgrounds.

### On-screen type (set in code)

- **Fonts:** Poppins Bold (or ExtraBold) for hook words, chapter titles, panel titles, big list headings and numbers; Inter for chips, list lines, labels and captions (SemiBold or Bold for the main line, Regular for grey sub-lines).
- **Sizes (1920x1080):** hook words about 170 px capitals; "5 THINGS"-type headings about 84 px; list headings about 62 px; chapter titles about 46 px; panel titles about 42 px with a 3 px underline; list lines about 30 to 32 px; sub-lines about 21 to 24 px in grey; labels 20 to 22 px.
- **How words arrive:** a fade up with a small rise (about 15 px) on the spoken word; short lines beside the sphere may write on left to right at about 25 characters a second. One key word or number may be lilac.
- Never more than about twelve words on screen at once outside a list; a list never shows more than five rows.

## Motion and pacing

- **Measured from the full 17 minute source:** about 3,340 words, so about 195 words a minute overall and about 210 while talking (fast, energetic, almost no pauses). The face is on screen about 55% of the time. A hard cut about every 20 seconds; the face and the stage swap about every 15 to 20 seconds; a graphic beat lasts 5 to 20 seconds, and a list beat can stay up 30 to 60 seconds while its rows build.
- **Write for about 170 to 180 words a minute** with the Bill voice at normal speed (never speed it up or slow it down). Keep the lines short and the pauses under half a second, except a beat of about 0.4 s before each graphic beat so the build has room.
- **Face, then graphic, then face.** The presenter talks, the cut lands on a graphic beat for one idea, then back. With a Light or Medium face amount, two or three graphic beats can follow each other.
- **Chapters.** The video runs in numbered chapters (five to eight in 15 minutes). Each opens on a chapter card (2 to 3 seconds) and the video closes on the recap menu scrolling through them.
- **Builds, not cuts.** Inside a beat, parts build in order on the spoken word: the sphere fades in and grows from 90 to 100%, the bracket draws (stub, spine, stubs), chips slide in 14 px from the right, the dashed zone draws on, grid squares light in a wave from the left, list rows rise in one by one, recap rows fill with lilac. Ease out on every arrival, about 0.4 to 0.6 seconds each.
- **Living stage.** The star mesh turns slowly the whole time (about a quarter turn a minute), and graphic stages push in about 2 to 3% over the beat. Nothing is ever a still with only a zoom: every beat has at least one build on a spoken word.
- **Transitions.** Hard cuts between face and stage, on a word. The sphere may slide off the frame edge to end a beat. The hook opens with a fast montage (cards around the sphere, short write-on lines) in the first 20 seconds.

**What the reel in `examples/preview.mp4` shows** (the first 20 seconds of the source, then one moment per editing move):

| Reel time | Move |
|---|---|
| 0 to 2.5 s | Presenter talks; the title in huge white capitals behind his head |
| 2.5 to 9 s | Montage: small cards around the glowing sphere, short lines writing on beside it |
| 9 to 13 s | Back to the presenter in the studio |
| 13 to 20 s | Black stage: the sphere rises in, short lines write on beside it, the sphere slides off the edge |
| 20 to 25 s | Avatar badge, link line and sphere, with cards stacked on the right |
| 25 to 30 s | "Initial Sample Test Group": a small grid grows into a big grid of violet squares |
| 30 to 35 s | Presenter in a card on the left, a two-step panel writing on to the right |
| 35 to 40 s | A list heading on the left, numbered items arriving on the right |
| 40 to 45 s | The face small in the lower left under a heading, a list of five cards on the right |

The full video's other moves (chapter cards, branch diagram, question card, mid-video hook word, topic cards, recap menu, screen card, name pill) are in `reference/frames/`.

## Sound

- **Voice:** ElevenLabs library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. Tell me which voice you are using when you show the script, and use another if I name it. Direct it as confident and conversational, a little fast. One take per chapter, with word timings. HeyGen gets the same audio.
- **Music:** `sounds/music.ogg`, a slow dark synth bed with no beat to speak of. In the source the music never stops: it sits well under the voice for all 17 minutes and you notice it only in pauses. Keep it about 18 LU under the voice, lift it about 5 dB in any gap with no speech over 1.2 seconds (chapter cards, the recap), and fade it out over the last 3 seconds.
- **Sound effects:** small and sparse. In the source no effect is louder than the voice; they sit 2 to 3 dB under the voice's loudest moments and mark only a graphic arriving or a scene change. About one effect per graphic beat, plus ticks on a grid or a list; none on face shots except the hook title.

| File | Where it lands | Level | Prompt for a custom ElevenLabs version |
|---|---|---|---|
| `sweep.ogg` | The cut from the face to a graphic stage; the sphere sliding off the edge; the hook title arriving | peak about 18 dB under the voice's peak | "short dark synth sweep down, 0.3 s" |
| `orb.ogg` | The sphere appearing or lighting up; the chapter card's sphere rising | about 18 dB under | "soft synth shimmer swell, glassy, 0.4 s" |
| `pop.ogg` | A chip, card, tip card or list row settling (on the frame it stops moving) | about 20 dB under | "tiny soft digital pop, 0.2 s" |
| `tick.ogg` | A block of grid squares lighting, a recap row filling (one tick per row or block, never per letter or per square) | about 24 dB under | "very short soft UI tick" |

- **Mix:** voice normalised to -16 LUFS, music about -34 LUFS, effects by peak as above, then the full mix to -14 LUFS with a true peak of -1.5 dB. `kit/mix.py` does all of this from the voice file and a list of cue times.

The sources and licences are in `sounds/README.md`. All are public domain (CC0) and none is shared with another style.

## Build steps

### Stage 2: the script (text only)

1. Write it as one person talking to camera: short spoken sentences, "you" and "I", one idea per paragraph, at about 170 to 180 words a minute for the length I asked for. Split it into numbered chapters (one per part of the system), each with a short title.
2. Mark every paragraph as FACE (and which face form) or as a graphic beat (which move from "Look": sphere, branch, grid, step panel, block list, tip cards, chapter card, question card, hook word). Keep the FACE share to the face amount I picked, and say the share you got.
3. Open on the face with a strange or bold claim and the title as a hook word. Within 20 seconds, show the sphere and name the system it stands for. Plan one graphic beat for every new part of the system, one idea per beat. Close on the recap menu and the face.

Then stop and wait for my yes.

### Stage 4: the storyboard

1. List every shot: its line, its type (FACE form or graphic move), its length, its builds and on which word each lands, and which sound lands where.
2. Draw one still per graphic beat at full size with `kit/constellation.py` and the real words, and one frame per face shot with `placeholder_face()` (or a still from my HeyGen twin if it exists). Run `python3 kit/constellation.py` once first to check the fonts.
3. Compare every still with the reference frame for its move (`reference/README.md` lists them): glow from one corner, sphere edge violet to pink with a star mesh, words small and white, no more than twelve words outside a list.
4. Lay the stills out as a numbered sheet with the line and the move under each, and give the HeyGen minutes and cost for my face amount.

Then stop and wait for my yes.

### Stage 6: the final video

1. **Voice.** Make the voice-over with Bill, one take per chapter, with word timings.
2. **Face.** Render only the FACE lines with HeyGen from the same audio, cut at the exact word boundaries. Render the hook spots on a green background so they can be keyed for the hook title. The face leaves the moment its line ends.
3. **Graphics.** Render every graphic beat as frames at 30 fps from the kit, timing each build to its word (`prog(t, word_time, 0.5)`), with the slow push (`camera()`) and the turning star mesh (`t`). `kit/demo.py` shows the pattern; split long beats over several processes.
4. **Hook title.** Key the presenter out of the hook spot and set the title between the set and the person with `hook_title()`, frame by frame.
5. **Edit.** Join face and graphics with hard cuts on words. Face-card and step-panel beats use the HeyGen frames inside `face_card()` or the left third.
6. **Sound.** Write the cue times (cut to stage, sphere, each settle, each grid block) and run `kit/mix.py voice.wav cues.json mix.wav`.
7. **Encode.** H.264 at CRF 16 or lower, 30 fps, AAC 192 kbps, so the dark gradients don't band.
8. **Check.** Watch it through once at full size, then run "Checks".

## Do's and don'ts

- Do keep one hero object, the sphere, all video long, so it becomes the system.
- Do let the glow come from one corner (or the bottom centre on chapter cards) and keep the rest near black.
- Do build every graphic beat on the spoken words: brackets draw, chips slide, squares light, rows rise.
- Do split long videos into numbered chapters with a chapter card each, and end on the recap menu.
- Do use the face forms (face card, step panel, question card) to keep the face present when the face amount is Light.
- Do keep sub-lines grey and small, and only one lilac word or number per line.
- Don't add a second accent colour, a bright background or a light theme.
- Don't put long sentences on screen; the presenter says them. Lists stop at five rows.
- Don't render more face than I picked, or leave the face on after its line ends.
- Don't hold a still stage with only a zoom; something must build.
- Don't use more than one sound per moment, or an effect louder than the voice.
- Don't copy the inspiration's set, face, words, title, chapter names or sponsor.

## Checks

Before you call the video done:

- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video look like the same series as `reference/frames/` (dark violet stage, glowing sphere, small white words), without the inspiration's face, set, words or brand.
- The first face spot is in the first 15 seconds, the sphere appears within 20 seconds, and the face share matches the face amount I picked (say the measured share).
- Every graphic beat shows one idea and has at least one build on a spoken word; no beat is a still with a zoom.
- Every chapter has its chapter card, and the recap menu lists them all in order.
- Every on-screen word is spelled right, lands with the voice, and is readable on a phone at the video's size; no text is cut off.
- No banding in the violet gradients or the sphere's bloom at full size.
- The voice is clear over the music for the whole video; no effect is louder than the voice; the mix is -14 LUFS with true peak at or under -1.5 dB.
- The final file plays from start to end with sound.
