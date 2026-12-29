# bash as.sh <frames dir> <out dir>    loops, posters, key frames, card clips and the joined silent film
set -e; F=$1;O=$2;mkdir -p $O/analysis $O/card;A=$O/analysis;C=$O/card;X="-c:v libx264 -pix_fmt yuv420p -movflags +faststart -an";R="in_range=pc:out_range=tv"
one(){ ffmpeg -v error -y -framerate 30 -i $F/$1/%04d.jpg -vf scale=960:540:flags=lanczos:$R $X -crf 22 -preset slow $A/$1.mp4; ffmpeg -v error -y -i $F/$1/$2.jpg -vf scale=960:540:flags=lanczos -q:v 3 $A/$1.jpg; }
one line 0125 & one pop 0125 & wait; one depth 0120 & one route 0212 & wait; one key 0117 & one crowd 0115 & wait
k(){ ffmpeg -v error -y -i $F/$2.jpg -vf scale=960:540:flags=lanczos -q:v 3 $A/kf-0$1.jpg; }
k 1 line/0125;k 2 pop/0125;k 3 depth/0120;k 4 route/0212;k 5 key/0117;k 6 crowd/0115
ffmpeg -v error -y -framerate 30 -i $F/film/%04d.jpg -vf scale=$R $X -crf 21 -preset medium $A/hero.mp4; ffmpeg -v error -y -i $F/pop/0125.jpg -q:v 3 $A/hero.jpg
(ffmpeg -v error -y -i $A/hero.mp4 -vf scale=1280:720:flags=lanczos $X -crf 22 -preset medium $C/video.mp4)&
for s in "960 540 hover-hd" "480 270 hover";do set -- $s;ffmpeg -v error -y -ss 24 -t 7 -i $A/hero.mp4 -vf scale=$1:$2:flags=lanczos $X -crf 24 -preset slow $C/$3.mp4 & done
ffmpeg -v error -y -ss 24 -t 7 -i $A/hero.mp4 -vf "fps=10,scale=480:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=64[p];[b][p]paletteuse=dither=none" $C/preview.gif
wait;ffprobe -v error -show_entries format=duration,size -of csv $A/hero.mp4
