# Kit

The code that built the example video. The agent adapts it for each new video.

- `comp.py` draws every frame: the clips, the push transition, headlines, frosted chips, counters, vignette and grain.
- `mix.py` mixes the voice, music and sound effects with ffmpeg.

The paths, words and timings inside them belong to the example video. A new video needs its own.

`mix.py` reads its sound files by name. Point it at `../sounds/` for the default set (`click.wav`, `tap.wav`, `shimmer.wav`, `hit.wav`, `music.mp3`), or at your own.
