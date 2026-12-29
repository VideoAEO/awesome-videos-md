# Kit

| File | What it is |
|------|------------|
| `film.js` | The whole film on one 1080x1920 canvas: the items in `ITEM`, when each pops, flies and lands in `EV`, the captions, the board and the shelves |
| `film.html` | The page that loads it |
| `cap.py` | Films it frame by frame in Chrome, 25 fps |
| `rall.sh` | Films all 840 frames with four browsers at once |
| `as.sh` | A loop per move, key frames and the joined film |
| `fonts/` | Fraunces, Londrina Solid and Poppins (Open Font License, https://openfontlicense.org) |

We don't include our speaker footage. Put at least 12.4 seconds of yours in as below (310 frames, 1920x1080, face in the middle), and run everything inside `kit/`:

```
mkdir -p face
ffmpeg -i you.mp4 -t 12.4 -vf "fps=25,scale=1920:1080,crop=1150:1080:390:0" -q:v 2 face/%04d.jpg
bash rall.sh
bash as.sh fr out ../sounds/music.mp3
```

To see one frame only: `python3 cap.py test 183 184`. Our example has no voice, so its short clip is reused. For a talking video, use footage as long as your script and set the times from the spoken words.
