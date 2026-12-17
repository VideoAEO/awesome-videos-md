# Glass 3D default sounds

Use these if you don't have a sound tool. They were made entirely in code by `make_sounds.py`, with no samples, so they are free to use and share under the repo's MIT licence.

| File | Use it for |
| --- | --- |
| `click.wav` | A button press |
| `tap.wav` | A label or chip landing |
| `shimmer.wav` | Things dissolving or fading away |
| `hit.wav` | The two or three most important lines |
| `music.mp3` | A quiet 64 second pad that loops. Sits about 13 dB under the voice |

Every effect peaks at -1 dBFS; the mix sets the real level (see "Sound" in [`../VIDEO.md`](../VIDEO.md)). About seven effects in an 80 second video is enough.

With ElevenLabs connected, the agent makes a custom set from the prompts in `VIDEO.md` instead.
