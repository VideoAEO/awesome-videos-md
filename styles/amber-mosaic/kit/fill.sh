#!/bin/sh
# Makes the frames between every second Blender frame: sh fill.sh <rendered folder> <full folder> [first frame number]
mkdir -p "$2"; n=$(ls "$1"/*[02468].png | wc -l)
ffmpeg -v error -y -framerate 15 -pattern_type glob -i "$1/*[02468].png" -vf "tpad=stop_mode=clone:stop=2,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none" -frames:v $((n*2)) -start_number ${3:-0} "$2/%03d.png"
