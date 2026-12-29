# bash as.sh <frames dir> <music file> <out dir>   loops, posters, key frames, card clips and the joined film
set -e; F=$1;M=$2;O=$3;mkdir -p $O/analysis $O/card;A=$O/analysis;C=$O/card;X="-c:v libx264 -pix_fmt yuv420p -movflags +faststart";R="in_range=pc:out_range=tv"
one(){ ffmpeg -v error -y -framerate 30 -start_number $2 -i $F/%05d.jpg -frames:v $3 -vf scale=960:540:flags=lanczos:$R $X -an -crf 22 -preset slow $A/$1.mp4; ffmpeg -v error -y -i $F/$(printf %05d $4).jpg -vf scale=960:540:flags=lanczos -q:v 3 $A/$1.jpg; }
one horizon 20 126 70 & one land 140 116 200 & one fly 246 98 292 & wait; one rank 432 204 520 & one fill 636 186 750 & one rows 1012 180 1175 & wait
k(){ ffmpeg -v error -y -i $F/$2.jpg -vf scale=960:540:flags=lanczos -q:v 3 $A/kf-0$1.jpg; }
k 1 00070;k 2 00380;k 3 00292;k 4 00550;k 5 00780;k 6 01190
# one calm track, soft in and out
ffmpeg -v error -y -ss 8 -t 41 -i "$M" -af "afade=t=in:d=1.2,afade=t=out:st=37.6:d=3.4,loudnorm=I=-18:TP=-2:LRA=9,aresample=48000" $O/music.wav
ffmpeg -v error -y -framerate 30 -i $F/%05d.jpg -i $O/music.wav -vf scale=$R $X -crf 21 -preset medium -c:a aac -b:a 160k -shortest $A/hero.mp4; cp $F/00070.jpg $A/hero.jpg
ffmpeg -v error -y -i $A/hero.mp4 -vf scale=1280:720:flags=lanczos $X -crf 23 -preset medium -c:a copy $C/video.mp4 &
for s in "960 540 hover-hd" "480 270 hover";do set -- $s;ffmpeg -v error -y -ss 20.8 -t 7 -i $A/hero.mp4 -vf scale=$1:$2:flags=lanczos $X -an -crf 25 -preset slow $C/$3.mp4 & done
ffmpeg -v error -y -ss 4.6 -t 7 -i $A/hero.mp4 -vf "fps=10,scale=480:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=bayer" $C/preview.gif
wait;ls -la $A $C;ffmpeg -hide_banner -nostats -i $A/hero.mp4 -af ebur128 -f null - 2>&1|grep -E "^    I:|Duration"
