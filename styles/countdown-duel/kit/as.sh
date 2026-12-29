# bash as.sh <frames dir> <out dir>    loops, posters, key frames, hover clips and the joined silent film
set -e; F=$1;O=$2;mkdir -p $O/analysis $O/card;A=$O/analysis;C=$O/card;X="-c:v libx264 -pix_fmt yuv420p -movflags +faststart -an";R="in_range=pc:out_range=tv"
one(){ ffmpeg -v error -y -framerate 25 -i $F/$1/%04d.jpg -vf scale=540:960:flags=lanczos:$R $X -crf 22 -preset slow $A/$2.mp4; ffmpeg -v error -y -i $F/$1/$3.jpg -vf scale=540:960:flags=lanczos -q:v 3 $A/$2.jpg; }
rm -rf $F/clk;mkdir $F/clk;i=0;for m in start macro;do for f in $F/$m/*.jpg;do ln -s $(realpath $f) $F/clk/$(printf %04d $i).jpg;i=$((i+1));done;done
one hook number 0030 & one line flash 0115 & one glass glass 0070 & wait; one clk clock 0045 & one sheet screen 0092 & one score score 0055 & wait
k(){ ffmpeg -v error -y -i $F/$2.jpg -vf scale=540:960:flags=lanczos -q:v 3 $A/kf-0$1.jpg; }
k 1 hook/0032;k 2 line/0122;k 3 start/0050;k 4 macro/0040;k 5 snap/0088;k 6 score/0056
H=$O/h;rm -rf $H;mkdir $H;i=0;for m in hook line glass start macro sheet snap up score verdict end;do for f in $F/$m/*.jpg;do ln -s $(realpath $f) $H/$(printf %05d $i).jpg;i=$((i+1));done;done
ffmpeg -v error -y -framerate 25 -i $H/%05d.jpg -vf scale=$R $X -crf 22 -preset medium $A/hero.mp4; ffmpeg -v error -y -i $F/hook/0030.jpg -vf scale=720:-1 -q:v 3 $A/hero.jpg
(ffmpeg -v error -y -i $A/hero.mp4 -vf scale=720:1280:flags=lanczos $X -crf 23 -preset medium $C/video.mp4)&
for s in "540 960 hover-hd" "270 480 hover";do set -- $s;ffmpeg -v error -y -ss 0.4 -t 6.4 -i $A/hero.mp4 -vf scale=$1:$2:flags=lanczos $X -crf 24 -preset slow $C/$3.mp4 & done
ffmpeg -v error -y -ss 0.44 -t 6 -i $A/hero.mp4 -vf "fps=10,scale=300:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=bayer" $C/preview.gif
wait;rm -rf $H;ffprobe -v error -show_entries format=duration,size -of csv $A/hero.mp4
