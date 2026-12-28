# bash as.sh <frames dir> <out dir>    loops, posters, key frames, card clips and the joined silent film
set -e; F=$1;O=$2;mkdir -p $O/analysis $O/card;A=$O/analysis;C=$O/card;X="-c:v libx264 -pix_fmt yuv420p -movflags +faststart -an";R="in_range=pc:out_range=tv"
# name, first frame, number of frames, poster frame
one(){ ffmpeg -v error -y -framerate 30 -start_number $2 -i $F/%05d.jpg -frames:v $3 -vf scale=540:960:flags=lanczos:$R $X -crf 23 -preset slow $A/$1.mp4; ffmpeg -v error -y -i $F/$(printf %05d $4).jpg -vf scale=540:960:flags=lanczos -q:v 3 $A/$1.jpg; }
one face 0 90 80 & one fly 90 144 217 & one pins 234 162 306 & wait; one turn 396 150 521 & one chart 546 168 696 & one globe 714 168 850 & wait
k(){ ffmpeg -v error -y -i $F/$2.jpg -vf scale=540:960:flags=lanczos -q:v 3 $A/kf-0$1.jpg; }
k 1 00080;k 2 00531;k 3 00568;k 4 00686;k 5 00306;k 6 00870
ffmpeg -v error -y -framerate 30 -i $F/%05d.jpg -vf scale=$R $X -crf 25 -preset medium $A/hero.mp4; cp $F/00000.jpg $A/hero.jpg
ffmpeg -v error -y -i $A/hero.mp4 -vf scale=720:1280:flags=lanczos $X -crf 23 -preset medium $C/video.mp4 &
for s in "540 960 hover-hd" "270 480 hover";do set -- $s;ffmpeg -v error -y -t 7 -i $A/hero.mp4 -vf scale=$1:$2:flags=lanczos $X -crf 25 -preset slow $C/$3.mp4 & done
ffmpeg -v error -y -t 6.5 -i $A/hero.mp4 -vf "fps=10,scale=300:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer" $C/preview.gif
wait;ls -la $A $C
