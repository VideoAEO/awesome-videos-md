# bash as.sh <frames dir> <out dir> <music file>   loops, posters, key frames, card clips and the joined film
set -e; F=$1;O=$2;M=$3;mkdir -p $O/analysis $O/card;A=$O/analysis;C=$O/card;X="-c:v libx264 -pix_fmt yuv420p -movflags +faststart";R="in_range=pc:out_range=tv"
one(){ ffmpeg -v error -y -framerate 25 -start_number $2 -i $F/%04d.jpg -frames:v $3 -vf scale=540:960:flags=lanczos:$R $X -an -crf 23 -preset slow $A/$1.mp4; ffmpeg -v error -y -i $F/$(printf %04d $4).jpg -vf scale=540:960:flags=lanczos -q:v 3 $A/$1.jpg; }
k(){ ffmpeg -v error -y -i $F/$2.jpg -vf scale=540:960:flags=lanczos -q:v 3 $A/kf-0$1.jpg; }
one open 14 66 24 & one fly 76 84 115 & one flip 366 104 440 & wait; one row 472 64 500 & one mind 536 118 595 & one shelf 650 130 765 & wait
k 1 0003;k 2 0115;k 3 0245;k 4 0440;k 5 0640;k 6 0765
ffmpeg -v error -y -t 33.6 -i $M -af "afade=t=in:d=0.3,afade=t=out:st=31.6:d=2,loudnorm=I=-20:TP=-2:LRA=9" -ar 48000 $O/m.wav
ffmpeg -v error -y -framerate 25 -i $F/%04d.jpg -i $O/m.wav -vf "hqdn3d=1:1:3:3,scale=$R" $X -c:a aac -b:a 160k -shortest -crf 23 -preset medium $A/hero.mp4; ffmpeg -v error -y -i $F/0003.jpg -vf scale=720:-1 -q:v 3 $A/hero.jpg
ffmpeg -v error -y -i $A/hero.mp4 -vf scale=720:1280:flags=lanczos $X -c:a copy -crf 23 -preset medium $C/video.mp4 &
for s in "540 960 hover-hd" "270 480 hover";do set -- $s;ffmpeg -v error -y -ss 2.6 -t 6.6 -i $A/hero.mp4 -vf scale=$1:$2:flags=lanczos $X -an -crf 24 -preset slow $C/$3.mp4 & done
ffmpeg -v error -y -ss 2.6 -t 6.6 -i $A/hero.mp4 -vf "fps=10,scale=300:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer" $C/preview.gif &
wait; ls -la $A $C
