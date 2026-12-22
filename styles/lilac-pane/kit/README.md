# Kit

Every move is a web page that draws one exact moment with `render(t)`, at 1280x720 (rendered at 1920x1080).

| File | What it is |
|------|------------|
| `lp.js` | Shared parts: easing, the lilac and pale backgrounds, the sparkle, word blur-in, typing with coloured key words, the glass style |
| `open.html` | The name types on navy under a looping sparkle, a whip, then one line blurs in on lilac |
| `prompt.html` | A huge star shrinks into the prompt bar; the question types and chips pop in |
| `typing.html` | A message types in the chat bar, Send is pressed and the message lifts into the thread |
| `steps.html` | Job cards land, tick off and stack up under a progress bar; a pixel wipe closes it |
| `glass.html` | Frosted glass over room photos; the tab pill slides Chat, Calendar, Text |
| `ring.html` | Photo and app cards on a turning 3D ring |
| `close.html` | The name built from sliced strips, a sparkle and one short line |
| `cap.py` | Renders a move to JPEG frames |
| `assemble.py` | Encodes a loop per move, then joins them all with the music and effects |
| `img/` | Our room and card photos, made in OpenArt |
| `fonts/` | Inter and Outfit, with their Open Font Licenses |

Render and join:

```
python3 cap.py open 4.2 check 30,60,90        # a quick look at three frames
for m in "open 4.2" "ring 3.6" "prompt 3.4" "typing 4.2" "steps 4.2" "glass 5.2" "close 3.2"; do set -- $m; python3 cap.py $1 $2 frames/$1; done
python3 assemble.py "$PWD/frames" ../sounds out
```

`cap.py` looks for Chrome at `/usr/bin/google-chrome`; change `executable_path` if yours is elsewhere, or remove it to use Playwright's own Chromium. `assemble.py` writes the loops, key frames and the joined film to `out/analysis/`.
