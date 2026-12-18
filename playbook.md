# How every style runs

Every `VIDEO.md` in this repo follows the same six stages, so a person always knows what happens next. The "Start here" section at the top of each `VIDEO.md` is a copy of this page. If you change one, change them all.

## Before stage 1. Get the references

Words alone do not carry a look. Each style folder holds reference images (`reference/`), a finished example (`examples/`) and working code (`kit/`). A person pastes only a one-line prompt ("Make a [style] video with" and this repo's address), so the README, `AGENTS.md` and the first lines of every `VIDEO.md` all say the same thing: download this style's folder if it is not already here (only that folder, with a sparse checkout, so the download stays small as the repo grows), then look at the reference images and pull frames from the example video. The agent looks at them again when it judges its own stills and frames.

## Stage 1. Ask what video they want

Ask, in one message:

1. **What is the video about?** They can drop in a URL (a blog post, guide or page), paste text, or just describe it.
2. **Brand:** if they gave no link, ask for the name, one accent colour, and a logo if they have one. If they gave a link, do not ask for these: see "If they gave a link" below.
3. **Length:** suggest one that fits the content.
4. **Where will this video be used?** The answer sets the size of every still and the final file:
   - YouTube or a website: 1920x1080 (16:9)
   - Shorts, Reels or TikTok: 1080x1920 (9:16)
   - LinkedIn or Instagram feed: 1080x1350 (4:5)

   If they name somewhere else, ask for the size. Each style is written for one shape first; in another shape, keep the look and follow the style's notes on how to lay the frame out.

**If they gave a link, confirm the brand before anything else.** Open the link and read that site's brand: the name, the main colours (as hex codes), the fonts and the logo. Show what you found in a few lines and ask one question: "Should the video use this brand?" If they say yes, use it for the whole video and do not ask for brand details again. If they say no, or the link is not their own site (an article they want to talk about, say), ask for the name, accent colour and logo instead. If the site cannot be read, say so and ask. Do not write the script until the brand is settled.

A brand changes only what the style lets it change (usually the accent colour, the wordmark and sometimes the font). The style's look stays the style's look.

Then check the tools. Read the style's "Recommended tools" section and check which ones are connected. The agent, the free tools and anything the table marks Required must work before going on: if a Required tool is not connected, stop and say how to connect it. Every other paid tool has a free fallback in that table (stills moved in code, the person's own voice; sound effects and music ship in the style's `sounds/` folder), so a missing paid tool is never a reason to stop: say which fallback you will use and carry on.

## Stage 2. Write the script

If they gave a URL, read it. Write the spoken script from their content: about 150 words a minute, opening on a moment the viewer recognises, every fact taken from the source. Show it as plain text. Make no images and spend no credits at this stage.

## Stage 3. Wait for a yes on the script

Ask what to change. Apply changes and show it again if they ask for any. Do not start the storyboard until they approve the script.

## Stage 4. Make the storyboard

1. Split the approved script into shots. For each shot: the voice line, what is on screen, the on-screen words, the motion.
2. Make every still in the video's shape from stage 1.
3. Tell them what the full video will cost in paid credits before spending any.
4. Make the storyboard the way the style says (most styles: one still per shot on a single sheet, with the voice line under each). Give the style's reference stills to the image tool as a style reference, and compare each new still with them before showing anything.

## Stage 5. Wait for a yes on the storyboard

Show the storyboard. Ask what to change. Apply changes and show it again if they ask for any. Do not build until they approve it.

## Stage 6. Build the final video

Build it the way the style says: voice, picture, on-screen words, **sound effects** and music, then the mix. Check your own work against the style's checks, deliver one MP4 at the size from stage 1, and say what it cost.
