# bash assemble.sh <frames dir> <out dir>      loops, posters, key frames, card files and the joined silent film
set -e; F=$1;O=$2;mkdir -p $O/analysis $O/card;A=$O/analysis;C=$O/card;X="-c:v libx264 -pix_fmt yuv420p -movflags +faststart -an";R="in_range=pc:out_range=tv"
one(){ ffmpeg -v error -y -framerate 25 -i $F/$1/%04d.jpg -vf scale=960:540:flags=lanczos:$R $X -crf 23 -preset slow $A/$1.mp4; ffmpeg -v error -y -i $F/$1/$2.jpg -vf scale=960:540:flags=lanczos -q:v 3 $A/$1.jpg; }
one open 0060 & one wall 0070 & one board 0040 & wait; one lines 0100 & one stat 0100 & one columns 0099 & wait
k(){ ffmpeg -v error -y -i $F/$2.jpg -vf scale=960:540:flags=lanczos -q:v 3 $A/kf-0$1.jpg; }
k 1 open/0060;k 2 open/0130;k 3 wall/0025;k 4 board/0040;k 5 lines/0100;k 6 stat/0100
rm -f $O/list.txt;for m in open wall board stat lines columns close;do for f in $(ls $F/$m/*.jpg);do echo "file '$(realpath $f)'";done;done > $O/list.txt
H=$O/h;rm -rf $H;mkdir $H;i=0;sed "s/file '\(.*\)'/\1/" $O/list.txt | while read f;do ln -s $f $H/$(printf %05d $i).jpg;i=$((i+1));done
ffmpeg -v error -y -framerate 25 -i $H/%05d.jpg -vf scale=$R $X -crf 23 -preset medium $A/hero.mp4; cp $F/open/0000.jpg $A/hero.jpg
ffmpeg -v error -y -i $A/hero.mp4 -vf scale=1280:720:flags=lanczos $X -crf 23 -preset medium $C/video.mp4 &
cf=$F/wall/0025.jpg;ffmpeg -v error -y -i $cf -vf scale=1280:720:flags=lanczos -q:v 3 $C/card-hd.jpg;ffmpeg -v error -y -i $cf -vf scale=480:270:flags=lanczos -q:v 3 $C/card.jpg
for s in "960 540 hover-hd" "480 270 hover";do set -- $s;ffmpeg -v error -y -ss 5.8 -t 4.2 -i $A/hero.mp4 -vf scale=$1:$2:flags=lanczos $X -crf 24 -preset slow $C/$3.mp4;done
ffmpeg -v error -y -ss 5.72 -t 7.2 -i $A/hero.mp4 -vf "fps=10,scale=480:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=bayer" $C/preview.gif
wait;rm -rf $H $O/list.txt;ffprobe -v error -show_entries format=duration,size -of csv $A/hero.mp4
