# Tools for Glass 3D

| Tool | What it does here | Free or paid | Set up |
|------|-------------------|--------------|--------|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, runs every step | Paid | Install it and sign in |
| [OpenArt](https://openart.ai) (or a similar image tool) | Makes the 3D glass stills and animates each one into a short clip | Paid | An account with credits, plus the OpenArt connector in Claude |
| [ElevenLabs](https://elevenlabs.io) | Custom sound effects, the voice-over with word timings and the music bed | Paid | An account, plus the ElevenLabs connector in Claude |
| [ffmpeg](https://ffmpeg.org) | Slows and upscales the clips, encodes the video, mixes the sound | Free | `brew install ffmpeg` on a Mac |
| Python 3 with Pillow and NumPy | Draws the headlines, chips, counters and transitions on every frame | Free | `pip install pillow numpy` |
| [Inter](https://rsms.me/inter/) font | The headline and label type | Free | Download and install, or point the script at the font files |

## What it costs

This style is the most expensive part of the collection, because every shot is an AI-generated clip.

When the example video was made in November 2026, ten shots (about 80 seconds of video) used about 1,040 OpenArt credits: roughly 10 credits per still and 84 credits per 6 second clip at 720p. The voice, music and effects used about 2,400 ElevenLabs credits. Prices and models change, so the prompt tells the agent to check the current cost and stop if it is over your budget.

To spend less, use fewer shots and hold longer on each, or animate only the key shots and give the rest a slow zoom in code.

## Set up

1. Install Claude Code and sign in.
2. Connect OpenArt and ElevenLabs to Claude. Check that each account has credits.
3. Install ffmpeg, then run `pip install pillow numpy`.
4. Install the Inter font.
5. Make an empty folder for the video and open Claude Code in it.
6. Paste `VIDEO.md`. Claude asks what video you want and takes it from there.
