#!/bin/sh
# sh finish.sh frames ../sounds/music.ogg film.mp4
# Joins the drawn frames and the music.
ffmpeg -y -framerate 30 -i "$1/%04d.jpg" -i "$2" -shortest \
  -vf "scale=out_color_matrix=bt709:in_range=pc:out_range=tv" -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -c:v libx264 -crf 20 -preset slow -pix_fmt yuv420p -movflags +faststart \
  -af "loudnorm=I=-14.5:TP=-2.5:LRA=11,afade=t=in:d=0.05,afade=t=out:st=31.2:d=1.6" -ar 48000 -c:a aac -b:a 192k "$3"
