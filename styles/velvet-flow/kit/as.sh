# bash as.sh <frames dir> <out dir>    loops, posters, key frames, hover clips and the joined silent film
set -e; F=$1;O=$2;mkdir -p $O/analysis $O/card;A=$O/analysis;C=$O/card;X="-c:v libx264 -pix_fmt yuv420p -movflags +faststart -an";R="in_range=pc:out_range=tv"
one(){ ffmpeg -v error -y -framerate 25 -i $F/$1/%04d.jpg -vf scale=540:960:flags=lanczos:$R $X -crf 22 -preset slow $A/$1.mp4; ffmpeg -v error -y -i $F/$1/$2.jpg -vf scale=540:960:flags=lanczos -q:v 3 $A/$1.jpg; }
mkdir -p $F/lift; i=0; for m in close end; do for f in $F/$m/*.jpg; do ln -sf $(realpath $f) $F/lift/$(printf %04d $i).jpg; i=$((i+1)); done; done
one title 0040 & one flow 0118 & one carry 0028 & wait; one tray 0122 & one weigh 0065 & one lift 0040 & wait
k(){ ffmpeg -v error -y -i $F/$2.jpg -vf scale=540:960:flags=lanczos -q:v 3 $A/kf-0$1.jpg; }
k 1 title/0040;k 2 flow/0118;k 3 carry/0028;k 4 tray/0080;k 5 weigh/0065;k 6 close/0038
H=$O/h;rm -rf $H;mkdir $H;i=0;for m in title flow carry tray weigh close end;do for f in $F/$m/*.jpg;do ln -s $(realpath $f) $H/$(printf %05d $i).jpg;i=$((i+1));done;done
ffmpeg -v error -y -framerate 25 -i $H/%05d.jpg -vf scale=$R $X -crf 21 -preset medium $A/hero.mp4; cp $F/title/0036.jpg $A/hero.jpg
(ffmpeg -v error -y -i $A/hero.mp4 -vf scale=720:1280:flags=lanczos $X -crf 22 -preset medium $C/video.mp4)&
for s in "540 960 hover-hd" "270 480 hover";do set -- $s;ffmpeg -v error -y -ss 2.4 -t 5.2 -i $A/hero.mp4 -vf scale=$1:$2:flags=lanczos $X -crf 24 -preset slow $C/$3.mp4 & done
ffmpeg -v error -y -ss 2.4 -t 6.4 -i $A/hero.mp4 -vf "fps=10,scale=270:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=bayer" $C/preview.gif
wait;rm -rf $H;ffprobe -v error -show_entries format=duration,size -of csv $A/hero.mp4
