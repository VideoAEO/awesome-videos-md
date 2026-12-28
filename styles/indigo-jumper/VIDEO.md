# Indigo Jumper video style

A cartoon where the floor, the furniture and even the skin are the same deep indigo. Only the jumpers and a few props have a colour, so you always know who to look at. The jokes come from the faces, and when we go inside someone's head the whole picture cuts to black.

## At a glance

| | |
|---|---|
| **Good for** | Feelings, habits and awkward situations: saying no, asking for help, starting late. Explainers of 2 to 6 minutes. |
| **Not good for** | App demos, launch films and anything that has to look glossy. |
| **Best audience** | People who like a serious point made with a silly face. |
| **Pros** | One bright jumper on a dark world, so the eye always knows where to go. The characters are drawn in code, and the only paid tool you need is Claude. |
| **Cons** | It lives on the acting, so every scene needs a clear feeling and a small joke. It is dark, so it does not suit light, airy brands. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/indigo-jumper
```

Then open and look at every image in `styles/indigo-jumper/reference/` and pull a few frames from `styles/indigo-jumper/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/indigo-jumper/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the narrator says, from my content, and beside each line write what the character does and what gets drawn. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the narrator's voice if I want one, the drawings timed to it, and music or sound effects only if I want them, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Character, scenes and words | HTML canvas filmed in Chrome, starting from `kit/` | Required, free |
| Voice (optional) | **ElevenLabs**. Pick a voice that is calm and kind, a little dry, with word timings | Record the script yourself, or tell the story without words |
| Music (optional) | `sounds/music.mp3`. Included, free to use | Already included |
| Assembly | ffmpeg, and the font Amatic SC (in `kit/`) | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic, script or article | An idea for the character, a brand colour, a logo for the end card |

**General vibe:** use made-up examples. Never show made-up facts as if they were real ones about my product.

**How much face:** there is no presenter in this style, so skip that question in stage 1. Ask instead who the character should be, and suggest three.

**Does not make:** product demo, promo, thought leadership, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example: Bartle, a polite hippo who finds it hard to say no. Nothing from any other video is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (31 s, 16:9, music only) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for the character and every move | Start from this code |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: design my own character and tell my own story. Don't reuse Bartle and his friends.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 24 frames a second. Characters are drawn 12 times a second; the camera and the sliding wall run at 24.
- **Line.** Black ink with round ends: 5.6 px in wide shots, 7 px in close-ups at 1080p. No taper.
- **One indigo.** Skin, floor and furniture share one flat colour. Only the outline separates them.
- **Jumpers.** One bright jumper per character, kept in every scene.
- **Black stage.** For what happens inside a head: black ground, and a 7 px cream edge round the characters.
- **Paper.** Soft grain over everything, 3 to 6%, never moving.
- **Colours.** Indigo `#35366F`: skin, floors, furniture, empty stages. Ink `#17130E`: every outline, roll-necks, the black stage. Lilac grey `#807D97`: the wall behind busy scenes. Faint line `#6B6880`: drawings on the wall. Marigold `#F3B233`: the main character’s jumper. Cream `#F4EFE8`: eyes, teeth, thought clouds, lettering. Soft pink `#F7A79D`: the small inner character. Hatch red `#8D2F3B`: behind the door in the jumper. Mint `#72EEB0`: another jumper, small props. Magenta `#C0178F`: another jumper, icing on a cake. Tomato `#D9402C`: another jumper. Leaf green `#6F9A37`: another jumper, plants.

### On-screen type (set in code)

- **Short lines:** Amatic SC Bold, about 140 to 190 px. Cream on indigo or black.
- **Words in clouds:** Amatic SC Bold, about 120 to 230 px. Ink on cream.
- **The one big word:** Drawn as pen strokes, more than half the height of the frame. Cream on black, 45 px line.

## Shot types

1. **The walk.** Side-on, full body, in front of the lilac wall. The wall slides past and the character stays in place.
2. **The close-up.** Head and shoulders on plain indigo. Nothing behind, so the face does everything.
3. **The line-up.** Several animals, each in a jumper of its own, each with a cream thought cloud.
4. **The black stage.** For what goes on inside. The character gets a cream edge, like a paper cut-out.
5. **The outburst.** The mouth takes over the face and ink scribbles jump round it.
6. **The quiet room.** A whole room in outline only. Here the colour comes from the jumper on its hook, a shower cap, a duck and a small pink friend.

## Motion and pacing

- **One thing too many.** Walk: one full step cycle takes 1 second, or 12 drawings. The head, ears and pile each move a little after the body. Hand-over: a hand drops something from a hatch every 1.1 s. The knees dip and the pile squashes when it lands. Face: a quick grin each time, then the eyebrows climb a bit higher than before. Wall: slides behind the walk at a steady speed, about a quarter of the screen a second.
- **Everybody is thinking it.** Slide: one slow camera move along the line, 4.6 s from end to end. Clouds: pop up one by one, 0.3 s apart, each in 4 drawings with a small overshoot. Swap: the daydreams turn into the same word, 0.12 s apart, and each face wakes up with its cloud.
- **The voice inside.** Knock: three knocks on the inside of a jumper dot, 0.2 s apart. The eyes look down. Push in: the camera moves in by about a third in 0.6 s. Shout: two mouth shapes swap 12 times a second, and the scribbles change every other drawing. Shut: a hand pushes the small one back down and closes the door, then the camera pulls out to a guilty smile.
- **The smile that will not stay.** Push: two fingers lift the corners of the mouth in 0.2 s. The face holds for half a second. Drop: let go, and the mouth falls past where it started, then settles. Pegs: one goes on, then the other 0.08 s later. The eyes go wide. Hold: a fixed grin and one twitching eyelid for over a second.
- **It all comes out.** Build: the pegs ping off, the cheeks fill for 0.8 s and small marks shake round the head. Squash: the head drops and squeezes for 2 drawings before the shout. Shout: full size in one drawing, then held for about a second with two mouths and three sets of scribbles taking turns. Dive: the camera goes into the mouth in 0.3 s, and the black of the mouth becomes the next stage. Word: two letters drawn in half a second, then perfectly still.
- **A small no.** Still room: only breathing, steam and a bobbing duck. The ask: a box slides in. Both eyes slide open, a palm goes up in 3 drawings, and the box leaves. Close: a black cloud with scalloped edges closes in 0.85 s and leaves a small window. Last line: two short lines of text, half a second apart.

## Sound

- **Voice (optional):** calm and kind, a little dry. It leads, and the pictures follow its words.
- **Music (optional):** light jazz, about 15 to 20 dB under the voice. Fade it out before the loudest moment so the shout lands in silence. `sounds/music.mp3` is included.
- **Sound effects (optional):** small and few, only if I ask.
- **Mix:** about -14 LUFS with a voice, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the narrator says, and what the character does. Give each scene one idea the viewer can see. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Character.** Design my character with the kit's drawing code: front, side and four expressions. Use the same one in every scene.
3. **Shots.** Pick one of the six shot types for each beat.
4. **Stills.** Draw one finished still per shot with the kit.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** If I want one, make it or use my recording, and get the time of every spoken word.
7. **Draw.** Start each scene from the closest one in `kit/`. Time each action to its word.
8. **Render** each scene (see `kit/README.md`), then join them with ffmpeg and add the sound.
9. **Check** a frame every half second: no clipped limbs, nothing crossing the words, the character the same in every scene.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do paint the skin, the room and the furniture in the same indigo, and let the outline do the work.
- Do give each character one bright jumper and keep it in every scene.
- Do act with the eyes first, then the mouth, then the body.
- Do show a feeling as something you can touch: pegs, a door, a pile.
- Do cut to black for what happens inside someone’s head, and add the cream edge.
- Do go quiet and still right after the loudest moment.
- Don't add gradients, shadows or shine.
- Don't colour the background objects. If everything is bright, nobody stands out.
- Don't animate the characters at 24 drawings a second. They lose their hand-made feel.
- Don't let words shake or drift.
- Don't caption every line. Two or three words, now and then, are plenty.
- Don't copy the example's story, character or words. Copy the look.

## Style values

```yaml
style: Indigo Jumper
format: 16:9
colour:
  world-and-skin: "#35366F"
  ink: "#17130E"
  wall: { fill: "#807D97", drawings: "#6B6880" }
  cream: "#F4EFE8"
  jumpers: ["#F3B233", "#72EEB0", "#C0178F", "#D9402C", "#6F9A37"]
  texture: soft paper grain over everything, 3-6%, never moving
line: { width: 5.6px wide shots, 7px close-ups at 1080p, round ends, no taper }
type: { font: Amatic SC Bold, size: 120-190px, big-word: drawn strokes, 45px }
character:
  body: one round jumper shape, black roll-neck, tube arms and legs
  skin: same as the background
  eyes: cream with black pupils, flat lids, short brows
motion:
  drawings: 12 per second (each held for 2 frames)
  camera-and-wall: 24 per second
  walk-cycle: 12 drawings
  blink: 3 drawings
  cloud-pop: 4 drawings, small overshoot
  before-a-shout: 2 squashed drawings
  shout: { mouths: 2, scribbles: 3 sets, change: every 2 drawings }
  dive-into-mouth: 0.3s
  closing-cloud: 0.85s
black-stage: { ground: "#17130E", cut-out edge: cream, 7px }
pacing: { average shot: ~6s, quick run: 1-2s }
sound: { voice first, light music 15-20 dB under it, silence before the shout, final mix about -14 LUFS }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/indigo-jumper/) again and compare: every move in your video matches its clip there.
- Skin, floor and furniture are the same indigo in every scene.
- Each character keeps the same jumper from start to end.
- Black stages have the cream edge all the way round.
- The picture goes quiet and still right after the loudest moment.
- Every word is spelled right.
- Every fact about my product came from me.
- The final file plays from start to end with sound.
