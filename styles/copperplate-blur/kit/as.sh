# bash as.sh <frames dir> <out dir>   joins the frames into the film and one loop per move (30 fps, silent)
set -e; F=$1; O=$2; mkdir -p $O; T="-colorspace bt709 -color_primaries bt709 -color_trc bt709 -pix_fmt yuv420p -movflags +faststart"; V="scale=out_color_matrix=bt709:in_range=pc:out_range=tv"
ffmpeg -nostdin -v error -y -framerate 30 -i $F/%04d.jpg -vf $V $T -c:v libx264 -crf 22 $O/film.mp4
L(){ ffmpeg -nostdin -v error -y -framerate 30 -start_number $2 -i $F/%04d.jpg -frames:v $(($3-$2)) -vf "$V:w=960:h=540:flags=lanczos" $T -c:v libx264 -crf 23 $O/$1.mp4; }
L ring 0 190; L push 205 398; L guests 401 486; L plate 651 870; L split 918 1090; L birds 1187 1400
