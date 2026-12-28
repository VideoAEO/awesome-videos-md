# bash assemble.sh <frames dir> <out dir>      loops, posters, key frames, card files and the joined silent film
set -e; F=$1;O=$2;mkdir -p $O/analysis $O/card;A=$O/analysis;C=$O/card;X="-c:v libx264 -pix_fmt yuv420p -movflags +faststart -an";R="in_range=pc:out_range=tv"
one(){ [ -d $F/$1 ] || return 0; ffmpeg -v error -y -framerate 25 -i $F/$1/%04d.jpg -vf scale=960:540:flags=lanczos:$R $X -crf 22 -preset slow $A/$1.mp4; ffmpeg -v error -y -i $F/$1/$2.jpg -vf scale=960:540:flags=lanczos -q:v 3 $A/$1.jpg; }
one open 0050 & one words 0080 & one pics 0030 & wait; one lines 0095 & one app 0150 & one notice 0030 & wait
k(){ [ -f $F/$2.jpg ] || return 0; ffmpeg -v error -y -i $F/$2.jpg -vf scale=960:540:flags=lanczos -q:v 3 $A/kf-0$1.jpg; }
k 1 open/0050;k 2 words/0085;k 3 pics/0060;k 4 lines/0095;k 5 app/0165;k 6 notice/0030
H=$O/h;rm -rf $H;mkdir -p $H;i=0;for m in open words pics lines app near notice close;do [ -d $F/$m ] || continue;for f in $F/$m/*.jpg;do ln -s $(realpath $f) $H/$(printf %05d $i).jpg;i=$((i+1));done;done
ffmpeg -v error -y -framerate 25 -i $H/%05d.jpg -vf scale=$R $X -crf 21 -preset medium $A/hero.mp4; cp $(realpath $H/00000.jpg) $A/hero.jpg
ffmpeg -v error -y -i $A/hero.mp4 -vf scale=1280:720:flags=lanczos $X -crf 23 -preset medium $C/video.mp4
for s in "960 540 hover-hd" "480 270 hover";do set -- $s;ffmpeg -v error -y -ss 0 -t 8.8 -i $A/hero.mp4 -vf scale=$1:$2:flags=lanczos $X -crf 24 -preset slow $C/$3.mp4;done
ffmpeg -v error -y -ss 0 -t 8.6 -i $A/hero.mp4 -vf "fps=10,scale=480:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=bayer" $C/preview.gif
rm -rf $H;ffprobe -v error -show_entries format=duration,size -of csv $A/hero.mp4
