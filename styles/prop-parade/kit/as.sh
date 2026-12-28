# bash as.sh <frames dir> <out dir> <music file or none>   loops, posters, key frames, card clips and the joined film
set -e; F=$1;O=$2;M=$3;mkdir -p $O/analysis $O/card;A=$O/analysis;C=$O/card;X="-c:v libx264 -pix_fmt yuv420p -movflags +faststart";R="in_range=pc:out_range=tv"
# name, first frame, number of frames, poster frame
one(){ ffmpeg -v error -y -framerate 25 -start_number $2 -i $F/%04d.jpg -frames:v $3 -vf scale=540:960:flags=lanczos:$R $X -an -crf 23 -preset slow $A/$1.mp4; ffmpeg -v error -y -i $F/$(printf %04d $4).jpg -vf scale=540:960:flags=lanczos -q:v 3 $A/$1.jpg; }
k(){ ffmpeg -v error -y -i $F/$2.jpg -vf scale=540:960:flags=lanczos -q:v 3 $A/kf-0$1.jpg; }
if [ "$4" != hero ]; then
one rise 34 88 108 & one beam 123 72 183 & one globe 195 81 250 & wait; one whip 266 104 364 & one neon 366 82 429 & one table 446 108 488 & wait
k 1 0014;k 2 0075;k 3 0183;k 4 0250;k 5 0364;k 6 0488; fi
SR=48000; AU="-an"; IN=""; if [ -n "$M" ] && [ "$M" != none ]; then ffmpeg -v error -y -t 22.6 -i $M -af "afade=t=in:d=0.25,afade=t=out:st=21.0:d=1.6,loudnorm=I=-17:TP=-2:LRA=9" -ar $SR $O/m.wav; IN="-i $O/m.wav"; AU="-c:a aac -b:a 160k -shortest"; fi
ffmpeg -v error -y -framerate 25 -i $F/%04d.jpg $IN -vf "hqdn3d=1.5:1.5:4:4,scale=$R" $X $AU -crf 25 -preset medium $A/hero.mp4; ffmpeg -v error -y -i $F/0014.jpg -vf scale=720:-1 -q:v 3 $A/hero.jpg
ffmpeg -v error -y -i $A/hero.mp4 -vf scale=720:1280:flags=lanczos $X -c:a copy -crf 22 -preset medium $C/video.mp4 &
for s in "540 960 hover-hd" "270 480 hover";do set -- $s;ffmpeg -v error -y -ss 0.36 -t 6.6 -i $A/hero.mp4 -vf scale=$1:$2:flags=lanczos $X -an -crf 24 -preset slow $C/$3.mp4 & done
ffmpeg -v error -y -ss 0.4 -t 6 -i $A/hero.mp4 -vf "fps=10,scale=300:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer" $C/preview.gif
wait; ls -la $A $C
