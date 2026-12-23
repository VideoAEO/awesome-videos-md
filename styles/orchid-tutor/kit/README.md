# Kit

Every move is a web page that draws one exact moment with `render(t)`, at 1280x720 (rendered at 1920x1080).

| File | What it is |
|------|------------|
| `ot.js` | Shared parts: easing, the four gradient stages with their light band, frosted glass tiles, word-by-word text, line icons, stickers, the font, and `faceAt()` for the presenter frames |
| `caption.html` | The presenter with a caption building word by word at the bottom, and a slow push-in |
| `punch.html` | A hard punch-in on the presenter, a glass stat pill counting up beside the head, a short line under it |
| `trio.html` | One tile splits into three on lilac, dashed lines draw, labels build, the last tile turns teal and gets a sticker |
| `prompt.html` | A caret line grows into a glass prompt box on sky; the job types out; a "Runs weekly" chip pops |
| `deck.html` | A heading builds on fog; five frosted chapter bars turn on a drum; the current one lifts and turns teal |
| `checks.html` | A glass note on dusk drops lines to three tiles; a bead of light lights each one; stickers pop |
| `close.html` | A teal glass tile with an icon, then the closing line |
| `cap.py` | Renders a move to JPEG frames |
| `assemble.py` | Encodes a loop per move, then joins them all with hard cuts, with the voice and music if you pass them |
| `fonts/` | Figtree, with its Open Font License |

The presenter: `caption.html` reads frames from `face/a/`, `punch.html` from `face/b/`. Cut them from your talking-head clip, as filmed (no filter), 4.2 s each:

```
mkdir -p face/a face/b
ffmpeg -ss 12 -t 4.2 -i my-clip.mp4 -vf fps=30,scale=1920:1080 -q:v 3 face/a/%04d.jpg
ffmpeg -ss 40 -t 4.2 -i my-clip.mp4 -vf fps=30,scale=1920:1080 -q:v 3 face/b/%04d.jpg
```

For longer stretches, set `window.FACE_MAX` (the number of frames) before `ot.js` loads. Without frames, those scenes render with an empty background, so you can check the words first. Our example used a HeyGen twin clip of the VideoAEO founder; those frames are not in the repo.

Render and join:

```
python3 cap.py caption 3.6 check 30,60,90        # a quick look at three frames
for m in "caption 3.6" "trio 4" "prompt 4.8" "punch 3.8" "deck 4" "checks 4.4" "close 2.6"; do set -- $m; python3 cap.py $1 $2 frames/$1; done
mkdir -p out
python3 assemble.py "$PWD/frames" out voice.wav music.ogg     # leave out the audio files for a silent film
```

The film comes out as `out/analysis/hero.mp4`. Change `ORDER` at the top of `assemble.py` for a different scene order.

`cap.py` looks for Chrome at `/usr/bin/google-chrome`; change `executable_path` if yours is elsewhere, or remove it to use Playwright's own Chromium.
