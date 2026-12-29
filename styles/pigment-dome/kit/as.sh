# bash as.sh <frames dir> <out dir>    loops, posters, key frames, hover clips and the joined silent film
set -e; F=$1;O=$2;mkdir -p $O/analysis $O/card;A=$O/analysis;C=$O/card;X="-c:v libx264 -pix_fmt yuv420p -movflags +faststart -an";R="in_range=pc:out_range=tv"
one(){ ffmpeg -v error -y -framerate 30 -i $F/$1/%04d.jpg -vf scale=960:540:flags=lanczos:$R $X -crf 22 -preset slow $A/$1.mp4; ffmpeg -v error -y -i $F/$1/$2.jpg -vf scale=960:540:flags=lanczos -q:v 3 $A/$1.jpg; }
one flood 0100 & one rank 0050 & one grow 0135 & one inside 0110 & wait; one scene 0120 & one grey 0160 & wait
k(){ ffmpeg -v error -y -i $F/$2.jpg -vf scale=960:540:flags=lanczos -q:v 3 $A/kf-0$1.jpg; }
k 1 wash/0100;k 2 flood/0140;k 3 horizon/0088;k 4 grow/0135;k 5 inside/0110;k 6 scene/0120
H=$O/h;rm -rf $H;mkdir $H;i=0;for m in wash flood horizon rank grow inside scene grey end;do for f in $F/$m/*.jpg;do ln -s $(realpath $f) $H/$(printf %05d $i).jpg;i=$((i+1));done;done
ffmpeg -v error -y -framerate 30 -i $H/%05d.jpg -vf scale=$R $X -crf 20 -preset medium $A/hero.mp4; ffmpeg -v error -y -i $F/wash/0100.jpg -q:v 3 $A/hero.jpg
ffmpeg -v error -y -i $A/hero.mp4 -vf scale=1280:720:flags=lanczos $X -crf 22 -preset medium $C/video.mp4 &
for s in "960 540 hover-hd" "480 270 hover";do set -- $s;ffmpeg -v error -y -ss 0.5 -t 7 -i $A/hero.mp4 -vf scale=$1:$2:flags=lanczos $X -crf 24 -preset slow $C/$3.mp4 & done
ffmpeg -v error -y -ss 5 -t 7 -i $A/hero.mp4 -vf "fps=10,scale=480:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer" $C/preview.gif
wait;rm -rf $H;ffprobe -v error -show_entries format=duration,size -of csv $A/hero.mp4
