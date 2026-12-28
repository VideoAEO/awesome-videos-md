# bash assemble.sh <frames dir> <out dir>    loops, posters, key frames, card files and the joined silent film (25 fps)
set -e; F=$1;O=$2;A=$O/analysis;C=$O/card;mkdir -p $A $C;X="-c:v libx264 -pix_fmt yuv420p -movflags +faststart -an";R="in_range=pc:out_range=tv"
one(){ ffmpeg -v error -y -framerate 25 -i $F/$1/%04d.jpg -vf scale=540:960:flags=lanczos:$R $X -crf 23 -preset slow $A/$1.mp4; ffmpeg -v error -y -i $F/$1/$2.jpg -vf scale=540:960:flags=lanczos -q:v 3 $A/$1.jpg; }
one face 0010; one burst 0062; one place 0060; one map 0075; one press 0050; one town 0100
k(){ ffmpeg -v error -y -i $F/$2.jpg -vf scale=720:1280:flags=lanczos -q:v 3 $A/kf-0$1.jpg; }
k 1 place/0062;k 2 face/0046;k 3 burst/0062;k 4 map/0075;k 5 press/0050;k 6 town/0100
H=$O/h;rm -rf $H;mkdir $H;i=0;for m in burst place face map press town face2 close;do for f in $(ls $F/$m/*.jpg);do ln -s $(realpath $f) $H/$(printf %05d $i).jpg;i=$((i+1));done;done
ffmpeg -v error -y -framerate 25 -i $H/%05d.jpg -vf scale=$R $X -crf 22 -preset medium $A/hero.mp4; cp $F/burst/0000.jpg $A/hero.jpg
ffmpeg -v error -y -i $A/hero.mp4 -vf scale=720:1280:flags=lanczos $X -crf 23 -preset medium $C/video.mp4
# hover and gif start on the presenter (scene 3)
for s in "720 1280 hover-hd" "270 480 hover";do set -- $s;ffmpeg -v error -y -ss 8.36 -t 8 -i $A/hero.mp4 -vf scale=$1:$2:flags=lanczos $X -crf 24 -preset slow $C/$3.mp4;done
ffmpeg -v error -y -ss 8.36 -t 11 -i $A/hero.mp4 -vf "fps=10,scale=320:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer" $C/preview.gif
rm -rf $H;ffprobe -v error -show_entries format=duration,size -of csv $A/hero.mp4; ls -la $C
