# bash as.sh <frames dir> <out dir>    loops, posters, key frames, hover clips and the silent film. One timeline: loops are cut from it by time
set -e; F=$1;O=$2;mkdir -p $O/analysis $O/card;A=$O/analysis;C=$O/card;X="-c:v libx264 -pix_fmt yuv420p -movflags +faststart -an";R="in_range=pc:out_range=tv"
one(){ s=$(python3 -c "print(round($2*30))");n=$(python3 -c "print(round(($3-$2)*30))"); ffmpeg -v error -y -framerate 30 -start_number $s -i $F/%05d.jpg -frames:v $n -vf scale=960:540:flags=lanczos:$R $X -crf 20 -preset slow $A/$1.mp4; ffmpeg -v error -y -i $F/$(python3 -c "print('%05d'%round($4*30))").jpg -vf scale=960:540:flags=lanczos -q:v 2 $A/$1.jpg; }
one thread .8 8.0 7.4 & one fill 8.7 14.9 14.2 & one ring 22.5 29.8 27.8 & wait; one split 15.4 22.3 19.4 & one point 31.1 36.4 34.4 & one page 36.9 48.4 42.4 & wait
k(){ ffmpeg -v error -y -i $F/$(python3 -c "print('%05d'%round($2*30))").jpg -vf scale=960:540:flags=lanczos -q:v 2 $A/kf-0$1.jpg; }
k 1 7.4;k 2 14.4;k 3 19.4;k 4 27.8;k 5 34.4;k 6 39.9
ffmpeg -v error -y -framerate 30 -i $F/%05d.jpg -vf scale=$R $X -crf 20 -preset medium $A/hero.mp4; cp $F/00432.jpg $A/hero.jpg
ffmpeg -v error -y -i $A/hero.mp4 -vf scale=1280:720:flags=lanczos $X -crf 20 -preset medium $C/video.mp4 &
for s in "960 540 hover-hd" "480 270 hover";do set -- $s;ffmpeg -v error -y -ss 9.6 -t 9 -i $A/hero.mp4 -vf scale=$1:$2:flags=lanczos $X -crf 23 -preset slow $C/$3.mp4 & done
ffmpeg -v error -y -ss 10 -t 8.6 -i $A/hero.mp4 -vf "fps=10,scale=480:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" $C/preview.gif
wait;ffprobe -v error -show_entries format=duration,size -of csv $A/hero.mp4
