# bash assemble.sh <frames dir> <out dir>      loops, posters, key frames, card files and the joined silent film
set -e; F=$1;O=$2;mkdir -p $O/analysis $O/card;A=$O/analysis;C=$O/card;X="-c:v libx264 -pix_fmt yuv420p -movflags +faststart -an";R="in_range=pc:out_range=tv"
one(){ ffmpeg -v error -y -framerate 25 -i $F/$1/%04d.jpg -vf scale=960:540:flags=lanczos:$R $X -crf 23 -preset slow $A/$1.mp4; ffmpeg -v error -y -i $F/$1/$2.jpg -vf scale=960:540:flags=lanczos -q:v 3 $A/$1.jpg; }
one host 0132 & one reveal 0130 & one swap 0090 & wait; one count 0128 & one under 0165 & one docket 0140 & wait
k(){ ffmpeg -v error -y -i $F/$2.jpg -vf scale=960:540:flags=lanczos -q:v 3 $A/kf-0$1.jpg; }
k 1 host/0058;k 2 host/0132;k 3 swap/0090;k 4 under/0165;k 5 count/0128;k 6 docket/0140
H=$O/h;rm -rf $H;mkdir $H;i=0;for m in host reveal swap count under docket close;do for f in $(ls $F/$m/*.jpg);do ln -s $(realpath $f) $H/$(printf %05d $i).jpg;i=$((i+1));done;done
ffmpeg -v error -y -framerate 25 -i $H/%05d.jpg -vf scale=$R $X -crf 23 -preset medium $A/hero.mp4; cp $F/host/0000.jpg $A/hero.jpg
ffmpeg -v error -y -i $A/hero.mp4 -vf scale=1280:720:flags=lanczos $X -crf 23 -preset medium $C/video.mp4 &
cf=$F/host/0132.jpg;ffmpeg -v error -y -i $cf -vf scale=1280:720:flags=lanczos -q:v 3 $C/card-hd.jpg;ffmpeg -v error -y -i $cf -vf scale=480:270:flags=lanczos -q:v 3 $C/card.jpg
for s in "960 540 hover-hd" "480 270 hover";do set -- $s;ffmpeg -v error -y -ss 2.7 -t 6.4 -i $A/hero.mp4 -vf scale=$1:$2:flags=lanczos $X -crf 24 -preset slow $C/$3.mp4;done
ffmpeg -v error -y -ss 1.2 -t 13 -i $A/hero.mp4 -vf "fps=12,scale=640:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer" $C/preview.gif
wait;rm -rf $H;ffprobe -v error -show_entries format=duration,size -of csv $A/hero.mp4
