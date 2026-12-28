# Kit

One page draws the whole film on a 1920x1080 canvas. `render(t)` paints second `t` exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `film.html` | The film: times in `T`, captions in `CAP`, then one part per scene |
| `fw.js` | The parts: colours, easing, discs, icons, pills, captions, the presenter window and the page |
| `cap.py` | Films it: `python3 cap.py out` for all frames, `python3 cap.py out 4,8` for seconds 4 to 8, `python3 cap.py out at 5.2,14` for single frames |
| `fonts/` | Albert Sans, Instrument Serif Italic and DM Mono (Open Font License) |

Put your presenter footage in `face/`, next to this folder, as frames at 25 fps first (or set `FACE` to another folder):

```
mkdir -p ../face && ffmpeg -i presenter.mp4 -vf fps=25,scale=1920:-2 -q:v 2 ../face/%04d.jpg
```

`faceFrame` in `film.html` stops at frame 280. Raise that number to match your footage. Then film and encode:

```
python3 cap.py out
ffmpeg -framerate 25 -i out/%04d.jpg -vf "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -crf 18 -colorspace bt709 -color_primaries bt709 -color_trc bt709 film.mp4
```
