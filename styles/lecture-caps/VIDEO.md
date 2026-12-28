# Lecture Caps video style

A calm talk to camera with a few very loud words. When a line matters, it lands as one huge white word at a time. The rest is navy cards, four blocks of colour and tinted scenes. The camera swaps between a wide and a close size of the same shot. Four flat blocks of colour mark each change of part.

## At a glance

| | |
|---|---|
| **Good for** | Expert advice, opinion pieces and short lessons to camera. Videos from 2 to 6 minutes. |
| **Not good for** | Product demos with app screens, fast promos and data-heavy stories. |
| **Best audience** | Business viewers who want one clear idea from someone they trust. |
| **Pros** | One filmed shot is enough: the close view is a crop. Few graphics, all simple to make. |
| **Cons** | Leans on a good speaker (your own footage or an AI avatar) and a script with lines worth repeating. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/lecture-caps
```

Then open and look at every image in `styles/lecture-caps/reference/` and pull a few frames from `styles/lecture-caps/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/lecture-caps/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write what is on screen (the speaker, big words, a scene or a card). Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the words and cards timed to it, and quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| The presenter | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone or webcam. With no face at all, run the voice over scenes and cards |
| Big words, blocks, cards and strips | HTML canvas filmed in Chrome, starting from `kit/lc.js` | Required, free |
| Scenes | Blender (free), starting from `kit/blender/scenes.py` | Your own clips or free stock footage, tinted the same way |
| Voice | The voice in the presenter footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts Archivo and Libre Franklin | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic or script, and presenter footage (1920x1080 or larger, or an AI avatar) | A logo, short clips of the topic |
| Thought leadership | The idea in one sentence, two or three lines worth repeating, and presenter footage as above | A logo |

**General vibe:** use made-up examples. Never show made-up figures as if they were real ones about my product.

**How much face:** this is a presenter style, so when you ask how much of the video should show the face (stage 1), recommend about 70%, not 20%. If an AI presenter for that long costs too much, use more scenes and say what the video loses.

**Does not make:** product demo, promo, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up writing tool called "Inkmarrow". The presenter is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (29 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Seven frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for every move and scene | Start from this code. Change the words and scenes; keep the timing and the layouts |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video. It packs every move into 29 seconds, so it is much busier than a real video.

Copy the look, not the content: use my words, scenes and figures, not our quotes and objects.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, crop to the speaker and set long words at about 200 px.
- **Presenter.** One shot at two sizes: full frame, and cropped in by about a third. Footage exactly as filmed: no colour change, no filter, no dark corners.
- **Big words.** White capitals low in the frame, off the face, with a soft shadow. No box and no outline.
- **Scenes.** One object you can picture in a second. In a set of three, tint each one a single colour.
- **Colours.** Navy `#253047`: title and quote cards. Slate `#465A7B`: the side band, and the last block. Sky blue `#5FC9EC`: second block of the wipe. Coral `#FF6259`: first block of the wipe. White `#FFFFFF`: every big word, rule and line. Pale blue `#D5DDEC`: label on the side band. Old gold `#B87A1C`: tint, first scene. Pine green `#3E7A66`: tint, second scene. Brick red `#A93222`: tint, third scene.

### On-screen type (set in code)

- **One word over the speaker:** Archivo, weight 900, 75% width, 296 px. White capitals, soft shadow, low in the frame.
- **One word over a scene:** Archivo, weight 900, 75% width, 250 px. White capitals, low in the frame.
- **Title card:** Libre Franklin ExtraBold, 138 px. White on navy, set left.
- **Label on the band:** Libre Franklin ExtraBold, 74 px. Pale blue capitals on slate, two lines.
- **Quote card, the half to remember:** Libre Franklin ExtraBold, 130 px. White, centred.
- **Quote card, the other half:** Libre Franklin Light, 130 px. White, centred.
- **Name:** Libre Franklin ExtraBold, 58 px. White, top left under a thin line.
- **Role:** Libre Franklin Bold, 42 px. White, under the name.

## Shot types

1. **Wide shot with one word.** Head and shoulders, with the word across the chest.
2. **Real-world scene.** A real place or object that shows the point, with a slow camera move.
3. **Close shot.** The same camera, cropped in by about a third.
4. **Title card.** Navy, two lines on the left, a slate band with a label.
5. **Tinted scene with one word.** One simple idea, one colour, one word low in the frame.
6. **Quote card.** Two lines of words between two white lines.
7. **End card.** The badge draws itself, then the name and one line.

## Motion and pacing

- **One word at a time, then a cut.** Swap: Each spoken word replaces the last with no movement at all, every 0.2 to 0.5 s; the last one in a phrase stays longer. Name tag: A thin line runs in from the left edge in about 0.55 s; the name and role slide up under it. Carry: The last word stays put while the picture behind it cuts to a scene. Fade: It holds for about a second, then fades in about 0.6 s.
- **The picture slides apart in strips.** Slip: The scene splits into ten uneven upright strips that start slowly and speed up, some up, some down. Flash: For about four frames the strips turn coral and navy, like a negative. Land: The speaker comes together from the same strips in about 0.45 s. Word: One-word captions start as soon as the face is clear.
- **Four blocks deal out a title card.** Blocks: Coral, sky, navy and slate slide in from the right, one after another, 0.125 s apart, each taking about 0.6 s. Band: Slate stops early and becomes a side band with the label. Lines: The two lines slide up out of a hidden edge, about 0.12 s apart. Leave: The lines sink back in about 0.5 s while the blocks rise again, this time from the bottom.
- **Three tinted scenes, one word each.** Pull: The first scene slides up behind the slate block in about 0.6 s. Tint: Each scene leans hard towards one colour: gold, green, then red. Some of its own colour still shows. Word: One white word sits low in the frame and changes with the picture. Camera: Each scene creeps in or out by about 6%. Cuts: Hard cuts, about 1.3 to 1.8 s each here; 4 to 5 s in a real video.
- **A white line opens into a quote.** Draw: A thick white line grows across the chest of the live shot in about 0.75 s. Settle: Navy fades in over the whole picture in about 0.5 s, so no word lands on the face. Open: The line glides up to the middle and splits in two, and the quote shows between the halves in about 0.6 s. Close: The lines shut on the first quote in 0.4 s and open on the next.
- **The camera size jumps, the word stays.** Wide to close: A hard cut crops in by about a third, in the middle of a phrase. Hold: The word stays in exactly the same place across the cut. Back: The next cut goes back to wide under the last word. Fade: The last word fades over about 0.45 s.
- **Presenter:** on screen for about 70% of the video. The size changes about every 6 seconds.
- **Big words:** bursts of 1 to 3 seconds, about seven in a 4 minute video. Never the whole script.

## Sound

- **Voice:** leads everything. Swap each big word exactly when it is said.
- **Music (optional):** a light, steady beat, very quiet. Let it come forward for a moment on the title card.
- **Sound effects:** none.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the presenter says, and what is on screen. Mark the lines that get big words, the title, the scenes and the quotes. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the seven shot types.
3. **Cost check.** The words, cards and scenes spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit, with a frame of the presenter in place.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Presenter and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Scenes.** Use my clips, or build each object in Blender.
8. **Draw.** Build each move from the closest one in `kit/lc.js`.
9. **Render** each move with `cap.py`, then join them with ffmpeg and add the voice.
10. **Check** a frame every half second: nothing over the face, no clipped words, no filter on the speaker.
11. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do use the big words only for the lines you want people to repeat.
- Do start each word exactly when it is said.
- Do keep the last word on screen across a cut.
- Do swap between two camera sizes about every 6 seconds.
- Do give each tinted scene one simple idea, one colour and one word.
- Do make one half of a quote light and the other half heavy.
- Don't caption the whole video word by word. It stops being special.
- Don't bounce, scale or slide the big words. They only swap.
- Don't cover the face with a word.
- Don't colour the words. They are always white.
- Don't add a filter or tint to the speaker.
- Don't put more than two or three lines on a card.
- Don't copy the example's words, objects or name. Copy the look.

## Style values

```yaml
style: Lecture Caps
format: 16:9   # all sizes below are at 1920x1080
presenter: { two sizes of one shot: full frame and cropped in 1.36x, swapped with hard cuts about every 6s, footage as filmed }
big-word:
  font: Archivo 900 at 75% width   # free, Google Fonts
  size: 296px, capitals, white, centred, baseline ~1036px
  shadow: soft, "rgba(12,14,24,.55)", no box, no outline
  motion: none, hard swap on each spoken word
  last word: { stays across the cut, holds about 1s, fades in about 0.5s }
text font: Libre Franklin 300 / 400 / 700 / 800   # free, Google Fonts
name-tag: { line 610x4px from the left edge at y 54px, name 58px weight 800, role 42px weight 700, soft dark shadow behind }
blocks: { order: ["#FF6259", "#5FC9EC", "#253047", "#465A7B"], each 0.56s, 0.125s apart, ease "cubic-bezier(.4,0,.2,1)", from the right, then from the bottom }
title-card: { bg: "#253047", band "#465A7B" 500px wide, title 138px set left, label 74px "#D5DDEC" }
quote-card:
  line: 900x10px white at y 700, grows from the middle in 0.75s
  open: glides to y 540 and splits in 0.6s, halves end 410px apart
  text: 130px, two lines, one weight 800 and one weight 300
  bg: navy fades in over the live shot in 0.5s, before the text shows
strips: { 10 uneven upright strips, 0.7s to pull apart, 0.12s coral and navy flash, 0.45s to land }
tinted-scene: { one colour at 55 to 60%, slightly darkened, word 250px, baseline ~870px, camera creeps ~6% }
end-card: { three blocks from the right, ending on navy; badge ring draws in 0.6s; name 124px weight 800; one line 50px }
corner-badge: { 92px circle, top right, 78% opacity }
sound:
  voice: leads
  music: light steady beat, very low
  sfx: none
  master: { loudness: -14 LUFS, peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/lecture-caps/) again and compare: every move in your video matches its clip there.
- No big word covers the eyes or mouth.
- Every big word lands on the spoken word, and none of them moves.
- The blocks always cross in the same order: coral, sky, navy, slate (or your four colours).
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
