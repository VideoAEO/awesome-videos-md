# bash as.sh <frames dir> <out dir>    loops, posters, key frames, hover clips and the joined silent film
set -e; F=$1;O=$2;mkdir -p $O/analysis $O/card;A=$O/analysis;C=$O/card;X="-c:v libx264 -pix_fmt yuv420p -movflags +faststart -an";R="in_range=pc:out_range=tv"
join(){ rm -rf $O/$1;mkdir $O/$1;i=0;n=$1;shift;for m in $@;do for f in $F/$m/*.jpg;do ln -s $(realpath $f) $O/$n/$(printf %05d $i).jpg;i=$((i+1));done;done; }
one(){ ffmpeg -v error -y -framerate 24 -i $1/%0$4d.jpg -vf scale=960:540:flags=lanczos:$R $X -crf 20 -preset slow $A/$2.mp4; ffmpeg -v error -y -i $1/$3.jpg -vf scale=960:540:flags=lanczos -q:v 2 $A/$2.jpg; }
join r open out; one $O/r room 00135 5 & one $F/fill fill 0190 4 & one $F/dark dark 0115 4 & wait; one $F/sort sort 0150 4 & one $F/line line 0160 4 & one $F/rings rings 0165 4 & wait
k(){ ffmpeg -v error -y -i $F/$2.jpg -vf scale=960:540:flags=lanczos -q:v 2 $A/kf-0$1.jpg; }
k 1 open/0145;k 2 fill/0165;k 3 fill/0080;k 4 sort/0150;k 5 line/0165;k 6 rings/0170;k 7 stairs/0145
join h open out fill dark sort line rings stairs home end
ffmpeg -v error -y -framerate 24 -i $O/h/%05d.jpg -vf scale=$R $X -crf 21 -preset medium $A/hero.mp4; cp $F/fill/0200.jpg $A/hero.jpg
ffmpeg -v error -y -i $A/hero.mp4 -vf scale=1280:720:flags=lanczos $X -crf 21 -preset medium $C/video.mp4 &
for s in "960 540 hover-hd" "480 270 hover";do set -- $s;ffmpeg -v error -y -ss 14.4 -t 8 -i $A/hero.mp4 -vf scale=$1:$2:flags=lanczos $X -crf 24 -preset slow $C/$3.mp4 & done
ffmpeg -v error -y -ss 15 -t 7.5 -i $A/hero.mp4 -vf "fps=10,scale=480:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=bayer" $C/preview.gif
wait;rm -rf $O/h $O/r;ffprobe -v error -show_entries format=duration,size -of csv $A/hero.mp4
