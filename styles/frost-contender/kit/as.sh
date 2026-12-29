# bash as.sh <frames dir> <out dir> <music.m4a>    loops, posters, key frames, hover clips and the joined film
set -e; F=$1;O=$2;M=$3;mkdir -p $O/analysis $O/card;A=$O/analysis;C=$O/card;X="-c:v libx264 -pix_fmt yuv420p -movflags +faststart -an";R="in_range=pc:out_range=tv"
H=$O/h;rm -rf $H;mkdir $H;i=0;for m in splitA storm roll c1 c2 splitB c3 c4 stat chart score close end;do for f in $F/$m/*.jpg;do ln -s $(realpath $f) $H/$(printf %05d $i).jpg;i=$((i+1));done;done
P=$O/p;rm -rf $P;mkdir $P;i=0;for f in $(ls $F/c1/*.jpg | tail -20) $(ls $F/c2/*.jpg | head -62);do ln -s $(realpath $f) $P/$(printf %04d $i).jpg;i=$((i+1));done
one(){ ffmpeg -v error -y -framerate 25 -i $1/%04d.jpg -vf scale=540:960:flags=lanczos:$R $X -crf 22 -preset slow $A/$2.mp4; ffmpeg -v error -y -i $3 -vf scale=540:960:flags=lanczos -q:v 3 $A/$2.jpg; }
one $F/splitA split $F/splitA/0040.jpg & one $F/storm storm $F/storm/0050.jpg & wait; one $F/roll roll $F/roll/0104.jpg & one $F/c1 contender $F/c1/0070.jpg & wait; one $P swap $F/c2/0008.jpg & one $F/chart chart $F/chart/0085.jpg & wait; one $F/score score $F/score/0128.jpg
k(){ ffmpeg -v error -y -i $F/$2.jpg -vf scale=540:960:flags=lanczos -q:v 3 $A/kf-0$1.jpg; }
k 1 splitB/0040;k 2 roll/0104;k 3 c4/0065;k 4 stat/0048;k 5 chart/0085;k 6 score/0128
ffmpeg -v error -y -framerate 25 -i $H/%05d.jpg -i $M -map 0:v -map 1:a -vf scale=$R ${X/-an/} -c:a copy -crf 23 -preset medium $A/hero.mp4; cp $F/splitA/0000.jpg $A/hero.jpg
(ffmpeg -v error -y -i $A/hero.mp4 -vf scale=720:1280:flags=lanczos ${X/-an/} -c:a copy -crf 23 -preset medium $C/video.mp4)&
for s in "540 960 hover-hd" "270 480 hover";do set -- $s;ffmpeg -v error -y -ss 5.8 -t 6 -i $A/hero.mp4 -vf scale=$1:$2:flags=lanczos $X -crf 24 -preset slow $C/$3.mp4 & done
ffmpeg -v error -y -ss 5.8 -t 6 -i $A/hero.mp4 -vf "fps=10,scale=300:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=bayer" $C/preview.gif
wait;rm -rf $H $P;ffprobe -v error -show_entries format=duration,size -of csv $A/hero.mp4
