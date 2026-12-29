# Varnish Flock video style

An old oil painting moves in layers, then sinks into the dark. Ideas turn into black paper cut-outs and pictures typed out of words, until the letters break up into a flock of birds. Voice led.

## At a glance

| | |
|---|---|
| **Good for** | Explaining something you can't film: how software thinks, what a strategy means, a piece of research. YouTube videos of 3 to 6 minutes. |
| **Not good for** | App demos, quick promos and news. |
| **Best audience** | Curious viewers and buyers who enjoy a calm, well-made story. |
| **Pros** | It looks expensive, but the pictures are free museum art and the rest is drawn in code. No image credits to buy. |
| **Cons** | Needs a strong script and voice, and time to cut a painting into layers. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/varnish-flock
```

Then open and look at every image in `styles/varnish-flock/examples/keyframes/` and pull a few frames from `styles/varnish-flock/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/varnish-flock/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the voice says, from my content, and beside each line write what is on screen. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the voice, the scenes timed to it, music and small sound effects, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Painting and engravings | Open access museum pictures. We used the National Gallery of Art (nga.gov) | Free |
| Layers, words, paper, birds and moves | Python with OpenCV, starting from `kit/vf.py` and `kit/film.py` | Required, free |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts Sometype Mono, Hanken Grotesk and Source Serif 4 | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer, thought leadership.

| Type | Required assets | Optional assets |
|------|-----------------|-----------------|
| Explainer | An article or a script, and one question with its real answer | A painting you like, a logo |
| Thought leadership | The same, plus the one point you want people to remember | The same |

**General vibe:** pick one picture my idea reminds you of, and a painting that shows it. Ours was a needle in a haystack. Any person, company or answer on screen must be real, or clearly made up.

**How much face:** none. There is no presenter in this style.

**Does not make:** product demo, promo, testimonial, social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example, for a made-up tool called "Needlemere" that finds one answer in years of company notes.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (59 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Eight frames from it, one per shot type | Check every frame you make against them |
| `kit/` | The code for every move, with the pictures and fonts | Start from this code. Change the painting, shapes and words |

The video in `examples/preview.mp4` is the source of truth for the look. Copy the look, not the content: use my subject and my words, not Needlemere, its haystacks or its elephant.

## Look

- **Varnish.** Paintings are warm, a little faded, with canvas showing through.
- **Paper.** Labels, pages and cut-outs are real-looking paper with torn edges and small shadows.
- **Colour jobs.** Yellow marks words. Red means wrong or out of date. One flat page colour per question.

- **Varnish sky** `#C9B58A`: The painted sky, warm and faded.
- **Cloud pink** `#E4CDC9`: Painted clouds.
- **Field green** `#6E7A2C`: The land in the painting.
- **Hay** `#B9853F`: The haystacks, our example’s main object.
- **Night** `#110D14`: Under the ground, and every paper cut-out.
- **Word paper** `#E5E2DD`: Behind pictures made of words.
- **Page blue** `#A4C8E2`: The question page. Pick one flat colour per question.
- **Marker yellow** `#F6D646`: A stroke behind the words that matter.
- **Warning red** `#C4303E`: Words that are wrong or out of date.

### On-screen type (set in code)

- **Words that draw a picture:** Sometype Mono SemiBold, capitals, About 25 to 40 px at 1080p. Near black, broken and fainter at the edges.
- **Labels:** Hanken Grotesk Medium, 40 to 50 px. Dark ink on torn white paper.
- **Title strip:** Sometype Mono SemiBold, capitals, 44 px. White on torn black paper.
- **Question:** Hanken Grotesk Medium, 52 px. Dark navy, in a rounded box.
- **Answer:** Source Serif 4 Bold, 66 px. Dark navy, typed under the box.
- **Name at the end:** Hanken Grotesk SemiBold, 92 px. On torn white paper, with one small line under it.

## Shot types

1. **The painting.** An old landscape, cut into layers. Clouds, trees and grass each move a little.
2. **Under the ground.** Near black, with old engravings turned white. Here they are moths and butterflies.
3. **The hole in the page.** A shape cut out of black paper. The painting shows through it, with small paper labels on top.
4. **The window.** A black paper animal with a hole torn in its side. What’s inside changes about once a second.
5. **Picture made of words.** Haystacks typed from the word DECKS, a sun from CHATS, a field from EMAILS.
6. **Question and answer.** A flat colour page on the left, and what the machine is doing on the right.
7. **The flock.** Thousands of tiny birds fold and turn in front of the painted sky.
8. **Back home.** One bird leaves the flock and lands. The view opens up to the field from the start, and the name drops on.

## Motion and pacing

Twelve drawings a second, each held for two frames. The camera starts and stops slowly. Labels and answers never shake.

- **The painting moves, then sinks.** Drift: Clouds slide, and each strip of land rocks by a few pixels at its own speed. Surprise: One thing jumps through the scene in 1.5 s, then it is calm again. Sink: The camera drops below the ground in about 2 s, starting and stopping softly. Dark: The first white moths come up out of the black before the picture is gone.
- **A hole in black paper.** Grow: The shape grows from almost nothing in about 2 s, straightening as it comes. Inside: The painting keeps moving inside the hole. A soft shadow along the edge makes the paper look thick. Label: Three torn labels drop on, about half a second apart. Each lands in three drawings: too big, a little big, right.
- **A window that keeps changing.** Tear in: A new sheet with a torn edge comes down over the old picture in under a second. Open: A hole tears open in the paper animal in half a second, with a rough white edge. Swap: The thing inside changes about once a second: a key, a clock, then two short phrases. Go through: The camera flies into the hole until its paper fills the screen. That paper is the next scene.
- **A picture typed out of words.** Type it up: One haystack appears line by line, from the ground up, in under a second. It is built only from the word DECKS. Pull back: The camera pulls back over about 4 s while more stacks are typed in. Add: A sun is typed from CHATS and the field from EMAILS, so each thing has its own word. Flicker: Letters at the edges fade in and out three times a second. The middle stays still.
- **Watch it find the answer.** Make room: The colour page slides over to the left half in one second. Type the pile: A haystack of words is typed up on the right in 1.5 s. Look: A yellow stroke tries a few wrong lines, three a second. Thin out: Almost every word fades, until one line is left. It gets the marker and grows. Answer: The reply types out on the left in a serif.
- **Letters turn into birds.** Gather: The loose words gather into one full shape. Break up: Letters leave from the right side first and shrink into birds. Swap the world: The paper fades into the painted sky while the birds are leaving, over about 2 s. The colours turn cooler too. Fold: The flock turns like a sheet of cloth. Where it folds over itself, it goes dark.
- **Pacing:** change the look every 15 to 45 seconds in a long video. Go back to the painting at the end.

## Sound

- **Voice:** leads everything. Land each new picture on the word that names it.
- **Music:** calm, about 18 dB quieter than the voice.
- **Sound effects:** small and soft: paper tears, wind, typing, wings.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Find the one picture the idea reminds you of. Then two columns: what the voice says, and which shot type is on screen. Open in the painting, go under it, and come back to it. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Painting.** Find an open access painting with a clear front, middle and back. Check its licence on the museum's own page and note the title, artist and link.
3. **Cost check.** The picture spends no credits. Tell me the cost of the voice, if I use one.
4. **Stills.** One finished still per scene, made with the kit.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Record or make it. Get the time of every spoken word.
7. **Layers.** Cut the painting with `kit/prep.py`: sky, clouds, trees, strips of land, the main object. Paint in what was hidden behind each one.
8. **Times.** Set the scene starts at the top of `kit/film.py` so each scene lands on its words.
9. **Scenes.** Change the outline, words, question and answer. Keep the timing of each move.
10. **Render** with `python3 kit/film.py out.mp4`, then add voice, music and effects with ffmpeg.
11. **Check** a frame every half second: no gap at the edge of a layer, no label over another, no word picture you can't recognise.
12. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost, and list the pictures used.

## Do's and don'ts

- Do pick one old painting and come back to it at the end.
- Do draw 12 pictures a second and hold each for two frames.
- Do build each word picture from the word it stands for.
- Do give the inside of every cut-out a soft shadow.
- Do change scenes by tearing, sinking, sliding or flying through, not by cutting.
- Do keep yellow for the word that matters.
- Don't use a picture the museum has not marked as open access.
- Don't let the labels, questions or answers wobble. Only the paint and the edges move.
- Don't fill a word picture with sentences. Use single short words, and one word per object where you can.
- Don't use two flat colours on one page.
- Don't bring in modern photos or shiny 3D. They break the spell.
- Don't let the flock hide the words before people have read them.
- Don't copy the example's words, shapes or name. Copy the look.

## Style values

```yaml
style: Varnish Flock
format: 16:9, 1920 x 1080, 24 fps, 12 drawings a second (each held for 2 frames)
colour:
  sky: "#C9B58A"
  cloud: "#E4CDC9"
  night: "#110D14"          # the dark, and paper cut-outs
  word-paper: "#E5E2DD"
  label-paper: "#F3F3F0"
  ink: "#1C1A1E"
  page: "#A4C8E2"           # one flat colour per question
  marker: "#F6D646"
  warning: "#C4303E"
type:                        # all free, Google Fonts
  word-pictures: Sometype Mono 600, capitals, 25 to 40 px
  labels: Hanken Grotesk 500, 40 to 50 px, on torn paper
  question: Hanken Grotesk 500, 52 px
  answer: Source Serif 4 700, 66 px
painting:
  layers: sky, clouds, trees, 4 strips of land, haystacks
  strips-rock: up to 7 px sideways, 3.5 px up and down
  clouds: 5 to 9 px a second
word-pictures:
  grid: one letter per cell, 16 x 25 to 21 x 33 px
  edges: broken, change 3 times a second
paper:
  torn-page: about 0.7 s to cross the screen
  labels-land: 3 drawings, 122% then 108% then 100%
window:
  swap: about once a second
  exit: camera flies through the hole, about 1 s
flock:
  birds: 32,000
  leave: from one side to the other, over about 2 s
  shape: a folded sheet, darker where it overlaps
motion:
  camera: slow start, slow stop
  sink: about 2 s
sound: voice led, music, small paper, wind and typing sounds, about -14 LUFS
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/varnish-flock/) again and compare: every move in your video matches its clip there.
- Every picture is marked open access or CC0 on the museum's page.
- Every word picture is easy to recognise with the sound off.
- Labels, questions and answers never shake or drift.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
