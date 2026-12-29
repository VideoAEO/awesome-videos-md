# bash as.sh <frames dir> <out dir>    loops, posters, key frames, hover clips and the joined silent film
set -e; F=$1;O=$2;mkdir -p $O/analysis $O/card;A=$O/analysis;C=$O/card;X="-c:v libx264 -pix_fmt yuv420p -movflags +faststart -an";R="in_range=pc:out_range=tv"
one(){ ffmpeg -v error -y -framerate 25 -i $F/$1/%04d.jpg -vf scale=540:960:flags=lanczos:$R $X -crf 23 -preset slow $A/$1.mp4; ffmpeg -v error -y -i $F/$1/$2.jpg -vf scale=540:960:flags=lanczos -q:v 3 $A/$1.jpg; }
one ask 0055 & one moon 0075 & one reel 0090 & wait; one punch 0112 & one dots 0095 & one lamps 0085 & wait
k(){ ffmpeg -v error -y -i $F/$2.jpg -vf scale=540:960:flags=lanczos -q:v 3 $A/kf-0$1.jpg; }
k 1 ask/0010;k 2 moon/0060;k 3 reel/0090;k 4 punch/0112;k 5 dots/0095;k 6 lamps/0085
H=$O/h;rm -rf $H;mkdir $H;i=0;for m in ask title moon reel punch dots ad lamps twice close end;do for f in $F/$m/*.jpg;do ln -s $(realpath $f) $H/$(printf %05d $i).jpg;i=$((i+1));done;done
ffmpeg -v error -y -framerate 25 -i $H/%05d.jpg -vf scale=$R $X -crf 25 -preset fast $A/hero.mp4; cp $F/ask/0000.jpg $A/hero.jpg
(ffmpeg -v error -y -i $A/hero.mp4 -vf scale=720:1280:flags=lanczos $X -crf 24 -preset medium $C/video.mp4)&
# hover: the face in its circle over the headline, then the jumps
for s in "540 960 hover-hd" "270 480 hover";do set -- $s;ffmpeg -v error -y -ss 9.6 -t 5.6 -i $A/hero.mp4 -vf scale=$1:$2:flags=lanczos $X -crf 25 -preset slow $C/$3.mp4 & done
ffmpeg -v error -y -ss 9.9 -t 5.2 -i $A/hero.mp4 -vf "fps=10,scale=300:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=bayer" $C/preview.gif
wait;rm -rf $H;ffprobe -v error -show_entries format=duration,size -of csv $A/hero.mp4
