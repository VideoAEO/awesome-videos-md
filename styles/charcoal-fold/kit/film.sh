#!/bin/bash
# Joins fr/<scene>/ into out/analysis/hero.mp4 with the music, and cuts loops, posters, key frames and card files.
# bash film.sh <music file> <start second> <out folder>
K="$(cd "$(dirname "$0")" && pwd)"; MUS="$(realpath "${1:-$K/../sounds/music.ogg}")"; SS=${2:-0}; mkdir -p "${3:-out}"; O="$(realpath "${3:-out}")"; cd "$K"; mkdir -p $O/analysis $O/card
X="-c:v libx264 -preset medium -pix_fmt yuv420p -movflags +faststart -colorspace bt709 -color_primaries bt709 -color_trc bt709"; C="out_color_matrix=bt709:out_range=tv,format=yuv420p"
ls fr/{steps,letters,gather,window,coats,street,unfold}/*.jpg >/dev/null; for s in steps letters gather window coats street unfold; do for f in fr/$s/*.jpg; do echo "file '$PWD/$f'"; done; done > /tmp/list.txt
ffmpeg -v error -y -r 24 -f concat -safe 0 -i /tmp/list.txt -ss $SS -t 34.83 -i $MUS -vf "scale=1280:720:flags=lanczos:$C" -af "volume=3.3dB,alimiter=limit=0.78:level=false,afade=t=in:d=0.02,afade=t=out:st=32.4:d=2.4,aresample=48000" $X -crf 23 -c:a aac -b:a 192k -shortest $O/analysis/hero.mp4 &
for s in ${ONLY:-letters gather window coats street unfold}; do ffmpeg -v error -y -framerate 24 -i fr/$s/%04d.jpg -vf "scale=960:540:flags=lanczos:$C" $X -crf 25 -an $O/analysis/$s.mp4 & done; wait
P(){ ffmpeg -v error -y -i fr/$1.jpg -vf scale=$3:-2:flags=lanczos -q:v 3 $O/$2; }
P letters/0062 analysis/letters.jpg 960; P gather/0072 analysis/gather.jpg 960; P window/0088 analysis/window.jpg 960; P coats/0052 analysis/coats.jpg 960; P street/0100 analysis/street.jpg 960; P unfold/0052 analysis/unfold.jpg 960
P steps/0030 analysis/kf-01.jpg 1280; P letters/0040 analysis/kf-02.jpg 1280; P gather/0084 analysis/kf-03.jpg 1280; P window/0088 analysis/kf-04.jpg 1280; P coats/0080 analysis/kf-05.jpg 1280; P street/0100 analysis/kf-06.jpg 1280; P steps/0000 analysis/hero.jpg 1280
P gather/0084 card/card-hd.jpg 1280; P gather/0084 card/card.jpg 640
