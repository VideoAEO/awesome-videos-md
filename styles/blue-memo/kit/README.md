# Kit

Every move is a web page that draws one exact moment with `render(t)`, at 1280x720 (rendered at 1920x1080).

| File | What it is |
|------|------------|
| `bm.js` | Shared parts: easing, lines that rise with a vertical smear, soft fades, the red marker stroke, the blue blade, the speaker footage layer, and the Inter font |
| `talk.html` | The speaker full frame, with one jump cut that punches in on the face |
| `talkb.html` | A second talking beat, wide |
| `strike.html` | Cold open: a page greys out, a claim rises and a red marker strikes through it, the answer rises with a tick |
| `title.html` | Section card: a two-line title rises, the big blue number slides in at the edge, the blade comes from a corner |
| `card.html` | Speaker card: bullets fade in beside the speaker's window, then turn into ticks |
| `highlight.html` | A notes card where two yellow highlights light up in turn |
| `screen.html` | A dark app in the cobalt frame, the speaker in a corner, a red box and a chapter pill |
| `stats.html` | A big number counts up while weekly bars rise |
| `close.html` | The product mark and one line |
| `cap.py` | Renders a move to JPEG frames |
| `assemble.py` | Encodes a loop per move, then joins them all with hard cuts |
| `fonts/` | Inter (variable, normal and italic), with its Open Font License |

**Speaker footage.** The speaker pages read frames from `face/<name>/0001.jpg...` at 30 fps. Make them from your clip, as filmed, with no filter:

```
mkdir -p face/talk face/talk2 face/cam
ffmpeg -ss 0 -t 5 -i my-talk.mp4 -vf fps=30 -q:v 2 face/talk/%04d.jpg
ffmpeg -ss 20 -t 4 -i my-talk.mp4 -vf fps=30 -q:v 2 face/talk2/%04d.jpg
ffmpeg -ss 40 -t 10 -i my-talk.mp4 -vf fps=30,scale=1280:720 -q:v 2 face/cam/%04d.jpg
```

Render and join:

```
python3 cap.py title 3 check 15,45,80        # a quick look at three frames
for m in "talk 3.6" "strike 3.6" "stats 3.6" "title 3" "card 4" "highlight 3.6" "talkb 1.8" "screen 4.4" "close 2.4"; do set -- $m; python3 cap.py $1 $2 frames/$1; done
mkdir -p out
python3 assemble.py "$PWD/frames" out
```

The film comes out as `out/analysis/hero.mp4`, silent. Lay your talk's audio under it with ffmpeg. Change `ORDER` at the top of `assemble.py` for a different scene order.

`cap.py` looks for Chrome at `/usr/bin/google-chrome`; change `executable_path` if yours is elsewhere, or remove it to use Playwright's own Chromium.
