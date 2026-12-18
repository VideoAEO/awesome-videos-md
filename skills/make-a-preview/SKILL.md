---
name: make-a-preview
description: Make an original 10 second preview video for one style in this repo, so the style shows our own video instead of the inspiration it came from. Storyboard first with real hero graphics, then the clip after a yes, then swap it in everywhere and remove every trace of the inspiration.
---

# Make an original preview for a style

Use this when someone names a style and wants its example video replaced with an original one, or when [`add-a-style`](../add-a-style/SKILL.md) reaches its example step. The result is a 10 to 12 second clip made by us, filed as the style's only example, with nothing left from the inspiration.

There is **one stop**: the storyboard. Show it and wait for a yes before making the clip. Fix anything the person flags and show it again. After the yes, build, file and report without stopping, unless the person asks to see the clip first.

## Rules that never change

- **Copy the feel, never the content.** Use a new topic, new words, new objects and a made-up brand (never a real company, ours included). From the inspiration, keep only the shape of the script (for example: a common belief, the flip, the push to act) and the editing moves.
- **Keep the signature move.** Every style has one scene that makes it look slick (in Violet Glow, the frame flashing and shrinking into a post card on a feed). Name it before you storyboard and put it in the preview. A preview without it does not sell the style.
- **Only scenes the style does well.** Before you storyboard, list the kinds of scene the style carries well and the ones it doesn't. Drop the ones it doesn't, even if the inspiration has them. Interface screens look flat in a glowing, object-led style; realistic devices (a computer mouse, a phone, a laptop) look off in a style built on icon badges or abstract objects.
- **Real hero graphics in the storyboard.** If the style has rendered objects (chrome badges, cut-outs, 3D, photos), make them with the image tool the style's `tools.md` names (OpenArt), not with code stand-ins, so the storyboard shows the real look. Keep the objects one family: same material, same light, same thickness. Styles that are only type, shapes or screens drawn in code use code only.
- **Every frame on-style.** Check each still against "Look" in `VIDEO.md` and the style's `reference/`. A frame that looks like it belongs to another video is redone, not explained.
- **No voice-over.** The words on screen, the music and the sound effects carry the preview. Time the words to the music's beat.
- **Sound effects quiet and few.** Use only the style's own sounds from `sounds/`. About one effect per scene change, not one per word, and about one a second at most. Mix them well back (about 25 to 30 dB under the music's peaks; a hit about 18 dB under) so they are felt more than heard. The full mix to -14 LUFS, true peak -1.5 dB.
- **About 10 seconds**, 10 to 12 at most, in the style's main shape (9:16 for vertical styles, 16:9 for wide ones).
- **No trace of the inspiration in the repo or on the site** once filed: not the video, not frames, not file names, not a mention of where the style came from.

## Step 1. Read the style

1. Read the style's `VIDEO.md`, `tools.md`, `sounds/README.md` and `kit/`.
2. Look at the inspiration privately (it stays outside the repo). Write down for yourself:
   - the shape of its script, in one line;
   - the signature move, and how long it runs;
   - the scene kinds it uses, each marked "keep" or "drop" by the rule above;
   - its pacing: seconds per scene, words per second.
3. If the style is already in the repo with the inspiration as its example, note every file that came from it (in `examples/`, `reference/`, `kit/`), so step 5 can delete them all.

## Step 2. Script

Write 20 to 30 words for 10 seconds, in very short lines of 1 to 5 words, as on-screen text only. Follow the inspiration's shape, on a new topic in your own words. Mark the key word of each line: it becomes the big word on screen. Check it against the inspiration's words: no line, phrase or distinctive word in common.

## Step 3. Storyboard (the one stop)

1. Split the script into 4 to 6 scenes, one of them the signature move. For each scene: the words, what is on screen, the motion, the sound.
2. Make the hero graphics with the image tool. Generate on a plain background that cuts out cleanly (pure black for chrome, white for paper cut-outs), give the tool one or two of the style's `reference/stills/` as a style reference, and cut them out in code. Pick objects that stand for the scene's words as icons or symbols, never real gadgets or brand logos. Note the credits each image costs.
3. Draw one still per scene with the style's kit, put them on one sheet with the words under each, and check each against "Look".
4. Show the sheet with the script, what is different from the inspiration (topic, words, objects, scenes dropped and why), the signature move, and the credits spent so far. Wait for a yes. If the person flags a frame, redo it and save the rejected one for `reference/avoid/`.

## Step 4. Build the clip

Build from the approved storyboard with the style's kit: the words, motion, transitions and signature move as `VIDEO.md` says, the music bed, and the few quiet effects on the scene changes. Render in the cloud, not on the person's computer. Check frames from every scene against "Look", "Motion and pacing" and "Checks". If the clip had to do something `VIDEO.md` doesn't say, or the review changed a rule (a scene kind dropped, a quieter mix), write it into `VIDEO.md` now.

## Step 5. Swap it in

1. **`examples/`:** `preview.mp4`, a 3 second `preview.gif` (480 px wide, under 2 MB), `preview.jpg`, `storyboard.jpg`, one key frame per scene in `keyframes/`, and a `README.md` saying it was made with the prompt.
2. **`reference/`:** the hero graphics, cut out, in `stills/`; four or five finished frames in `frames/`; rejected and off-style images in `avoid/`, each named for what is wrong with it; a `README.md`.
3. **`kit/`:** the code that drew and rendered the clip, with a short README.
4. **Delete** every inspiration file noted in step 1.
5. **Text:** in `VIDEO.md`, describe the example (not the inspiration) and drop any wording about the inspiration. In `styles/index.md` set the Status to "Ready. Example made with the prompt", and update the style's line in `README.md` if the look changed.
6. **Website:** if the styles are shown on a site, replace its copies of the preview at the same names and sizes, and update the style's card text to match `VIDEO.md`.
7. **Check:** search the style folder and the site's copy for any inspiration frame, file name, handle or wording, and remove it. Old files remain in git history; say so in the report, because removing them needs a history rewrite.

## Step 6. Report

The clip, the storyboard, what changed in `VIDEO.md`, what was deleted, the image credits spent, and that you chose the sounds without hearing them.
