# Kit

One canvas film. `render(t)` draws any moment, so every frame comes out the same each time.

| File | What it is |
|------|------------|
| `film.js` | Everything: the hands, helpers, scenes, timings and words. Scene lengths are in `SC`, blurred stretches in `BLUR` |
| `watch.html` | A player with a slider, for checking timing (no sound, no motion blur) |
| `index.html` | The page the two scripts below open |
| `shot.mjs` | A sheet of stills from any scenes |
| `render.mjs` | Saves every frame as a JPEG |

Run from inside this folder:

```
npm install playwright && npx playwright install chromium
python3 -m http.server 8123 --bind 127.0.0.1 &
node shot.mjs sheet.jpg 4 till+1.5,yank+0.4,hands+1.6,pack+1.8     # quick look
node render.mjs 0 1 frames
ffmpeg -framerate 30 -i frames/%05d.jpg -i ../sounds/music.ogg -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac -shortest -movflags +faststart film.mp4
```

To go faster, run four at once: `node render.mjs 0 4 frames`, `node render.mjs 1 4 frames` and so on.

To use your own helpers, add a doodle to `DOODLE` (it returns where the eyes go) and a colour to `COL`. The jobs are in `JOBS`, the questions and replies in `Q`.
