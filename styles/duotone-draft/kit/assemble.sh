#!/bin/bash
# loops, stills, music and the finished film from film.mp4 (run in WORK)
set -e; O=out; mkdir -p $O/analysis $O/card $O/keyframes $O/frames; X="-c:v libx264 -preset slow -pix_fmt yuv420p -movflags +faststart"
loop(){ ffmpeg -y -v error -ss $2 -t $3 -i film.mp4 -an -vf scale=960:540:flags=lanczos $X -crf 23 $O/analysis/$1.mp4; ffmpeg -y -v error -ss $4 -i film.mp4 -frames:v 1 -vf scale=960:540:flags=lanczos -q:v 3 $O/analysis/$1.jpg; }
still(){ ffmpeg -y -v error -ss $2 -i film.mp4 -frames:v 1 -q:v 2 $1; }
[ -f music.ogg ] || { echo 'copy sounds/music.ogg here first'; exit 1; }
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 film.mp4)
A="afade=t=out:st=$(python3 -c "print($D-2.6)"):d=2.6"
M=$(ffmpeg -hide_banner -t $D -i music.ogg -af "$A,loudnorm=I=-15:TP=-1.5:LRA=14:print_format=json" -f null - 2>&1 | python3 -c "import sys,json; s=sys.stdin.read(); j=json.loads(s[s.rindex('{'):s.rindex('}')+1]); print(f\"measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}\")")
ffmpeg -y -v error -t $D -i music.ogg -af "$A,loudnorm=I=-15:TP=-1.5:LRA=14:linear=true:$M" -ar 48000 -ac 2 mix.wav
ffmpeg -y -v error -i film.mp4 -i mix.wav $X -crf 22 -c:a aac -b:a 192k -shortest $O/analysis/hero.mp4
loop draft 0 4.4 3.6 & loop sweep 15.3 4 16.6 & loop tiles 9.1 4.75 10.6 & loop dive 20.9 3.5 23.1 & loop valley 23.6 4.2 26.3 & loop loop 31.2 7 34.3 & wait
still $O/analysis/hero.jpg 3.7
i=1; for t in 3.7 7.3 10.85 19.2 28.8 32.5; do still $O/keyframes/0$i.jpg $t; ffmpeg -y -v error -i $O/keyframes/0$i.jpg -vf scale=960:540:flags=lanczos -q:v 3 $O/analysis/kf-0$i.jpg; i=$((i+1)); done
i=1; for t in 0.9 5.7 16.5 23.2 26.2 35.2; do still $O/frames/0$i.jpg $t; i=$((i+1)); done
C=16.55; ffmpeg -y -v error -ss $C -i film.mp4 -frames:v 1 -q:v 2 $O/card/card-hd.jpg; ffmpeg -y -v error -ss $C -i film.mp4 -frames:v 1 -vf scale=480:270:flags=lanczos -q:v 3 $O/card/card.jpg
for q in "hover 480:270" "hover-hd 960:540"; do set -- $q; ffmpeg -y -v error -ss 14.9 -t 5 -i film.mp4 -an -vf scale=$2:flags=lanczos $X -crf 25 $O/card/$1.mp4; done
cp $O/analysis/hero.mp4 $O/card/video.mp4
ffmpeg -y -v error -ss 14.9 -t 5 -i film.mp4 -vf "fps=12,scale=480:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=160[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" $O/preview.gif
ffmpeg -hide_banner -i $O/analysis/hero.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -14; ls -la $O/*
