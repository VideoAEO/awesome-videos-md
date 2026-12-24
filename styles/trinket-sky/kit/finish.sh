#!/bin/sh
# sh finish.sh frames ../sounds/music.ogg film.mp4
# Joins the drawn frames and the music.
ffmpeg -y -framerate 30 -i "$1/%04d.jpg" -i "$2" -shortest \
  -vf "scale=out_color_matrix=bt709:in_range=pc:out_range=tv" -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 \
  -c:v libx264 -crf 20 -preset slow -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 192k "$3"
