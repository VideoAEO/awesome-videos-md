# encode.sh <frames dir> <out dir>: loops, posters, shot stills, hero and card files. Drawn at 12 a second, played at 24.
F=$1; O=$2; mkdir -p $O/analysis $O/card; X="-c:v libx264 -preset slow -pix_fmt yuv420p -movflags +faststart -an"; f(){ printf '%s/%s/%04d.jpg' $F $1 $2; }
for m in dabs fall mind radio nine walk; do ffmpeg -v error -y -framerate 12 -i $F/$m/%04d.jpg -vf "fps=24,scale=960:540:flags=lanczos" $X -crf 23 $O/analysis/$m.mp4 & done; wait
# hero order; the first scene stops before its colour wash because the next one opens on black
rm -rf $F/hero $F/hover; mkdir $F/hero $F/hover; i=0; add(){ for n in $(seq $3 $4); do ln -s $(f $2 $n) $F/$1/$(printf %04d $i).jpg; i=$((i+1)); done; }
add hero dabs 0 50; for m in mind nine walk fall radio finish end; do add hero $m 0 $(($(ls $F/$m | wc -l)-1)); done
i=0; add hover dabs 14 50; add hover finish 8 40
ffmpeg -v error -y -framerate 12 -i $F/hero/%04d.jpg -vf fps=24 $X -crf 28 $O/analysis/hero.mp4 &
ffmpeg -v error -y -framerate 12 -i $F/hover/%04d.jpg -vf "fps=24,scale=480:-2:flags=lanczos" $X -crf 25 $O/card/hover.mp4
ffmpeg -v error -y -framerate 12 -i $F/hover/%04d.jpg -vf "fps=24,scale=960:-2:flags=lanczos" $X -crf 25 $O/card/hover-hd.mp4; wait
p(){ convert $(f $1 $2) -resize $3 -quality 86 $4; }
p dabs 47 960x $O/analysis/dabs.jpg; p fall 24 960x $O/analysis/fall.jpg; p mind 44 960x $O/analysis/mind.jpg; p radio 60 960x $O/analysis/radio.jpg; p nine 40 960x $O/analysis/nine.jpg; p walk 62 960x $O/analysis/walk.jpg
p dabs 24 960x $O/analysis/kf-01.jpg; p mind 44 960x $O/analysis/kf-02.jpg; p walk 8 960x $O/analysis/kf-03.jpg; p fall 22 960x $O/analysis/kf-04.jpg; p radio 32 960x $O/analysis/kf-05.jpg; p nine 34 960x $O/analysis/kf-06.jpg
p dabs 0 1920x $O/analysis/hero.jpg; p dabs 47 1280x $O/card/card-hd.jpg; p dabs 47 480x $O/card/card.jpg; cp $O/analysis/hero.mp4 $O/card/video.mp4
