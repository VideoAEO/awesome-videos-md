# bash as.sh <film.mp4> <out dir>    loops, posters, key frames, card clips and the joined silent film
set -e; F=$1; O=$2; mkdir -p $O/analysis $O/card; A=$O/analysis; C=$O/card; X="-c:v libx264 -pix_fmt yuv420p -movflags +faststart -an"
m(){ ffmpeg -v error -y -ss $2 -t $3 -i $F -vf scale=960:540:flags=lanczos $X -crf 23 -preset slow $A/$1.mp4; k $1 $4; }
k(){ ffmpeg -v error -y -ss $2 -i $F -frames:v 1 -vf scale=960:540:flags=lanczos -q:v 2 $A/$1.jpg; }
m sink 3.25 5.0 4.25 & m cutout 11.9 4.9 16.4 & m window 17.05 5.4 19.6 & m words 22.5 6.0 28.0 & wait
m answer 31.6 6.7 38.0 & m flock 43.3 5.7 48.4 & k kf-01 2.9 & k kf-02 9.4 & k kf-03 15.9 & k kf-04 20.7 & k kf-05 28.0 & k kf-06 35.4 & k kf-07 47.5 & k kf-08 57.7 & wait
ffmpeg -v error -y -i $F $X -crf 26 -preset medium $A/hero.mp4 & ffmpeg -v error -y -ss 15.9 -i $F -frames:v 1 -q:v 2 $A/hero.jpg &
ffmpeg -v error -y -i $F -vf scale=1280:720:flags=lanczos $X -crf 25 -preset slow $C/video.mp4 &
for s in "960 540 hover-hd" "480 270 hover"; do set -- $s; ffmpeg -v error -y -ss 12.6 -t 9 -i $F -vf scale=$1:$2:flags=lanczos $X -crf 25 -preset slow $C/$3.mp4 & done
ffmpeg -v error -y -ss 43.8 -t 5 -i $F -vf "fps=10,scale=480:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=bayer" $C/preview.gif & wait
ls -la $A $C | awk '{print $5,$9}'
