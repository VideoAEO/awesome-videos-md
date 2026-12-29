# bash as.sh <frames dir> <out dir>    loops, posters, key frames, hover clips and the joined silent film
set -e; F=$1;O=$2;mkdir -p $O/analysis $O/card;A=$O/analysis;C=$O/card;X="-c:v libx264 -pix_fmt yuv420p -movflags +faststart -an";R="in_range=pc:out_range=tv"
one(){ ffmpeg -v error -y -framerate 25 -i $F/$1/%04d.jpg -vf scale=540:960:flags=lanczos:$R $X -crf 22 -preset slow $A/$1.mp4; ffmpeg -v error -y -i $F/$1/$2.jpg -vf scale=540:960:flags=lanczos -q:v 3 $A/$1.jpg; }
one tags 0100 & one law 0120 & one tree 0185 & wait; one bars 0135 & one drain 0055 & one quote 0125 & wait
k(){ ffmpeg -v error -y -i $F/$2.jpg -vf scale=540:960:flags=lanczos -q:v 3 $A/kf-0$1.jpg; }
k 1 tags/0100;k 2 title/0040;k 3 law/0060;k 4 tree/0185;k 5 bars/0135;k 6 quote/0125
H=$O/h;rm -rf $H;mkdir $H;i=0;for m in tags title law tree bars drain quote close end;do for f in $F/$m/*.jpg;do ln -s $(realpath $f) $H/$(printf %05d $i).jpg;i=$((i+1));done;done
ffmpeg -v error -y -framerate 25 -i $H/%05d.jpg -vf scale=$R $X -crf 21 -preset medium $A/hero.mp4; cp $F/tags/0000.jpg $A/hero.jpg
(ffmpeg -v error -y -i $A/hero.mp4 -vf scale=720:1280:flags=lanczos $X -crf 22 -preset medium $C/video.mp4)&
for s in "540 960 hover-hd" "270 480 hover";do set -- $s;ffmpeg -v error -y -ss 0.4 -t 6 -i $A/hero.mp4 -vf scale=$1:$2:flags=lanczos $X -crf 24 -preset slow $C/$3.mp4 & done
ffmpeg -v error -y -ss 0.6 -t 7 -i $A/hero.mp4 -vf "fps=10,scale=300:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=bayer" $C/preview.gif
wait;rm -rf $H;ffprobe -v error -show_entries format=duration,size -of csv $A/hero.mp4
