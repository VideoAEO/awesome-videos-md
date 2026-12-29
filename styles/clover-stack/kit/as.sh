# bash as.sh <frames dir> <out dir> [music file]    loops, posters, key frames, joined film (with quiet music if given)
set -e; F=$1;O=$2;M=$3;A=$O/analysis;C=$O/card;mkdir -p $A $C;X="-c:v libx264 -pix_fmt yuv420p -movflags +faststart";R="in_range=pc:out_range=tv"
one(){ ffmpeg -v error -y -framerate 30 -start_number $2 -i $F/%05d.jpg -frames:v $(($3-$2)) -vf scale=960:540:flags=lanczos:$R $X -an -crf 23 -preset slow $A/$1.mp4;ffmpeg -v error -y -i $F/$(printf %05d $4).jpg -vf scale=960:540:flags=lanczos -q:v 3 $A/$1.jpg; }
one gather 123 228 162 & one rain 250 408 318 & one curves 486 720 717 & wait; one lens 738 960 930 & one climb 975 1300 1170 & one weigh 1323 1592 1560 & wait
i=1;for f in 60 318 717 880 1170 1560;do ffmpeg -v error -y -i $F/$(printf %05d $f).jpg -vf scale=960:540:flags=lanczos -q:v 3 $A/kf-0$i.jpg;i=$((i+1));done
N=$(ls $F|wc -l);D=$(python3 -c "print($N/30)");if [ -n "$M" ];then AU="-i $M";AF="-af atrim=0:$D,loudnorm=I=-22:TP=-3:LRA=7,afade=t=in:d=1,afade=t=out:st=$(python3 -c "print($N/30-2.5)"):d=2.5 -c:a aac -b:a 128k -ar 44100 -shortest";fi
ffmpeg -v error -y -framerate 30 -i $F/%05d.jpg $AU -vf scale=$R $X -crf 22 -preset medium $AF $A/hero.mp4 &
ffmpeg -v error -y -framerate 30 -i $F/%05d.jpg $AU -vf scale=1280:720:flags=lanczos:$R $X -crf 23 -preset medium $AF $C/video.mp4 & wait
ffmpeg -v error -y -i $F/00054.jpg -q:v 3 $A/hero.jpg
for s in "960 540 hover-hd" "480 270 hover";do set -- $s;ffmpeg -v error -y -ss 8.8 -t 6 -i $A/hero.mp4 -vf scale=$1:$2:flags=lanczos $X -an -crf 24 -preset slow $C/$3.mp4 & done
ffmpeg -v error -y -ss 8.8 -t 8 -i $A/hero.mp4 -vf "fps=10,scale=480:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=64[p];[b][p]paletteuse=dither=none" $C/preview.gif;wait;ls -l $A $C|awk '{print $5,$9}'
