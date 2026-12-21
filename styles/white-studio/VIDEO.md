# White Studio video style

A short live-action brand spot. One person stands in a seamless pale grey studio holding a laptop, and the request they are typing appears beside them as big white words, letter by letter, as if the studio wall were the screen. Over the shoulder, the laptop shows the result building. Then the studio fills: the same person now stands in the world they asked for (paintings on the walls, tools on the floor), and the film cuts to a full-frame close-up texture from that world (brushed paint, fabric, wood) with one closing line and the logo. Clean, human and fast. It suits a short promo or social ad for any product that turns a sentence into something real.

## At a glance

| | |
|---|---|
| **Good for** | Short brand spots and social ads, 10 to 20 seconds; promos for AI builders and creative tools where one sentence becomes a result; cut-downs for Reels and Shorts. |
| **Not good for** | Long demos, tutorials, explainers with several points, testimonials that need speech. Anything over about 30 seconds gets thin. |
| **Best audience** | Creators, small business owners and freelancers starting something: artists, makers, shops, studios. |
| **Pros** | Human and warm; looks like a real ad. Very few shots. The typed words are code, so the line is easy to change and translate. |
| **Cons** | Needs live-action footage of a person, either filmed or generated, and that is the hard part. Generated people must stay identical across shots. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/white-studio
```

Then open and look at every image in `styles/white-studio/reference/` and pull a few frames from `styles/white-studio/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/white-studio/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|------------------------------|
| The agent | **Claude** (Claude Code, on the strongest model you have) | Required |
| The person in the studio, the over-the-shoulder laptop shot, the filled studio | **My own footage**, shot on a phone or camera against a plain light wall (the best result). Otherwise **OpenArt** (or a similar tool) image-to-video: first a still of the person, then each shot from it so the person stays the same | No free route makes a real person move. Without footage or a video tool, use a still photo with a slow push, and tell me the video loses most of its life |
| The result on the laptop screen | My own screen recording, mapped onto the screen in code | A simple generic page built in code |
| The closing texture | **OpenArt** for a macro texture clip (paint, fabric, wood), or my own close-up footage | A still macro photo with a slow push |
| Every word | **Code: Python with Pillow**, starting from `kit/studio.py`, or HTML and CSS | Required, free |
| Sound effects | The set in `sounds/`: typing, whoosh, brush, click. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), for one closing line at most | No voice; the spot works on music and effects alone |
| Assembly | ffmpeg, the Inter font | Free |

Only Claude and the free tools are required, but this style needs footage of a person to look right: my own or generated. Say so before the script if neither is available.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Either my footage (a person in a plain light studio holding a laptop or phone, 1920x1080 or 4K, 3 to 5 clips of 3 to 6 seconds: wide, over the shoulder, the filled studio, a close-up texture) or one clear photo of the person to generate from (1080 px+, plain background); a screen recording of the result (1920x1080); a logo; the one sentence they type | The closing line; a brand colour for the closing texture |
| Social short | The same as a promo, filmed or generated in 9:16 | Logo |

**General vibe (no screenshots):** not used: this style always shows a person and a result. For a social short with no product to show, the laptop shows a simple generic page built in code.

**Presenter:** a person is on screen in most shots but never speaks to camera. If the person is generated, every shot must start from the same still so the face and clothes stay the same.

**Does not make:** product demo, explainer, thought leadership or testimonial (it is one sentence and one result, with no speech). Suggest a style from `styles/index.md` that does.

## Reference images

This style's example was made with this prompt. Nothing from the video that first inspired the style is kept here.

| Folder | What is in it | How to use it |
|--------|---------------|---------------|
| `examples/preview.mp4` | The example video (15.4 seconds, 16:9, 1920x1080, 24 fps, one closing voice line, sound effects and music) for a made-up website builder and a made-up potter | Watch it first, start to end. It is the source of truth for the look, the motion and the pacing |
| `examples/keyframes/` | One frame per scene: the empty studio with the first line typing, both lines with the person in front of the words, the shop on the laptop, the filled studio, the closing line on the glaze, the wordmark | Check every still and shot you make against them |
| `reference/frames/` | Five finished frames | The target for type: size, weight, position and how few words there are |
| `reference/stills/` | The four OpenArt stills the example was built from: the person in the empty studio, the over-the-shoulder laptop with a blank white screen, the filled studio, the glaze close-up | Give one or two to the image tool as a style reference, and start every shot of the person from one still |
| `reference/avoid/` | Rejected results, each named for what is wrong | Check your frames do not repeat them |
| `examples/storyboard.jpg` | The storyboard sheet the example was built from | The target for what a storyboard sheet looks like |
| `kit/` | The code that drew and rendered the example | Start from it rather than writing the renderer from scratch |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080, with the person centred in a wide shot and the words over the upper half. For 9:16 (1080x1920), the person fills the lower two thirds and the words sit in the top third, two or three short lines. For 4:5 (1080x1350), the 16:9 layout cropped to the middle. Sizes below are for 1920x1080; scale them to the short side.
- **The studio.** A seamless pale warm grey paper sweep, about `#BCB3AC` on screen (the floor a little lighter, `#C7BEB7`), soft even light, a faint shadow under the person's feet, nothing else. The person wears simple, casual clothes with one strong texture or colour.
- **The words.** Big white `#FFFFFF` type over the studio, left aligned, two lines: the first is what they want ("Build a shop"), the second the detail ("for my ceramics."), slightly heavier. It types letter by letter with a thin white caret. The signature: the person stands in front of the words, so part of a line passes behind them. Place the lines so the first letters typed are in the open (in the example the first line sits above the person's head and the second crosses the head and neck), and so only a small word is ever hidden, never the key word ("shop", "ceramics").
- **Over the shoulder.** A close shot over the person's shoulder onto the laptop: the result (a site, a page, a design) building on its screen, the keyboard and hands in soft focus.
- **The filled studio.** The same framing as the opening, but the studio is now full of the world from the request (shelves of pots, a wheel, bags of clay). Same person, same light.
- **The closing texture.** A full-frame macro of that world (glaze in sage, rust and cream; or paint, fabric, wood), slowly drifting, with one closing line centred in white, then the logo in white on the same texture.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Inter (free): SemiBold for the first typed line, Bold for the second, Medium for the closing line. If I said yes to a site's brand and its font is free, use that.
- **Sizes (1920x1080):** typed lines about 130 px; the closing line about 92 px; the logo about 96 px tall (the example's sizes).
- **Shadow:** a soft 25 percent black shadow behind white type so it reads on the pale studio.

## Motion and pacing

- **Few shots, each held:** four to six shots in 15 seconds, hard cuts.
- **How the example is timed** (15.4 seconds; use it as the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 2.4 s | The person in the empty studio, typing; the first line types in from 0.25 s, in the open, and the second line follows behind them; both are done by about 2 s |
  | 2.4 to 4.8 s | Both lines hold with a blinking caret; a key click just before the cut |
  | 4.8 to 8.8 s | Over the shoulder: the result builds on the laptop, the camera drifts in |
  | 8.8 to 11.2 s | The filled studio: the same person, now in their world, looks up |
  | 11.2 to 13.7 s | Full-frame glaze texture; the closing line, spoken once |
  | 13.7 to 15.4 s | The logo on the texture |

- **Words from the first frame:** typing starts within a quarter second, and the first letters land where they can be read. An opening that shows only a caret, or letters typing behind the person, reads as empty.
- **Typing** at about 16 letters a second with the caret blinking 1.5 times a second; it finishes and holds before the cut.
- **The camera** drifts slowly in each shot (a gentle push or slide), never still and never fast.
- **The texture** drifts sideways slowly under the closing line.

## Sound

The music rises steadily through the spot with a small effect on each cut. The voice, if any, is one closing line.

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a warm, clear library voice and tell me which. Direct it as warm and simple, one line at the end only (the example speaks its closing line). Keep the music about 5 dB lower under it.
- **Music:** one bright, building indie-pop or acoustic-electronic bed, no vocals. Use `sounds/music.ogg` (55 seconds; take a 15 to 20 second section that builds) unless I ask for a new one. Normalise it to about -16 LUFS.
- **Sound effects:** few and real. Use the set in `sounds/`:

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|-----------|--------|
  | Typing | The lines typing (cut to length) | "Soft laptop typing, close, natural" |
  | Whoosh | The cut into the filled studio and into the texture | "A short soft air swish" |
  | Brush | Under the closing texture | "A short dry paintbrush stroke on canvas" |
  | Click | The return key at the end of the typed line | "A single soft laptop key press, slightly heavier" |

- **Mix:** typing about 14 dB under the music, the other effects 16 to 20 dB under. Full mix to -14 LUFS, true peak -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the sentence the person types (two lines, under about 40 letters in all), what the laptop shows, what the filled studio holds, the closing texture and the closing line (four to six words). Keep every fact from my source. Show it as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per shot: framing, what moves, the words on screen, the length, the sound. Save it as `storyboard.md`. Check that every shot has footage or a planned generated clip.
3. **Cost check.** Generated shots cost credits per clip (usually four or five clips); say the total, and offer to use my own footage instead.
4. **Footage.** If generating: first one still of the person (OpenArt, Nano Banana 2, 16:9, 2K), then every other still from it as an image reference, then animate each shot with image-to-video (the example used Veo 3.1 lite, about 120 credits for 4 s and 180 for 6 s, with "locked-off static camera" in the prompt; the push is added in code). For the laptop shot, ask for a blank pure white screen so the result can be mapped onto it in code:

   > [SHOT, e.g. Wide shot of a person standing still and typing on an open laptop held in one arm], in a seamless pale warm grey photo studio, soft even light, a faint floor shadow, calm, photoreal, a slow gentle camera push. No text, no logos on the laptop or clothes.

   Regenerate any clip where the face, clothes or laptop change, hands look wrong, or text appears.
5. **Sheet.** One frame per shot, numbered, with the words and move under each, and the key frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Frames.** Cut the footage to length. Cut the person out of every frame of the wide shot (`kit/matte.py`, then `kit/fixmatte.py` so the laptop is solid) and put the words between the studio and the person. Track the laptop's white screen (`kit/track.py`) and map my screen recording onto it. Render with `kit/render.py` at the footage's frame rate (24 for Veo clips). Generated clips can carry thin black bars at the top and bottom: crop them with the camera push (start it at 1.02).
7. **Check frames.** Compare with `examples/keyframes/` and `reference/frames/`: the words read over the studio, the person looks the same in every shot, the laptop screen is sharp.
8. **Sound.** Place the effects from `sounds/`, add the music, mix as above.
9. **Deliver.** One MP4 at the size I chose in stage 1, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep the studio seamless, pale and empty until the filled shot.
- Do type the request as two short lines in big white type.
- Do keep the same person, clothes and framing between the empty and filled studio.
- Do end on a full-frame texture from the person's world.
- Don't have the person talk to camera.
- Don't add captions, lower thirds or extra text.
- Don't make it longer than the idea: 10 to 20 seconds.
- Don't hide the key word, or the first letters typed, behind the person.
- Don't copy another brand's logo, line, person, artwork or footage. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/white-studio/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, and the key words are never behind the person.
- The person's face, clothes and laptop are the same in every shot.
- The typed lines finish and hold at least 0.5 seconds before the cut, and read on a phone.
- Every on-screen word is spelled right and no text is cut off at the video's size.
- The final file plays from start to end with sound.
