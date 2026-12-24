#!/bin/bash
# BLENDER_PY=/path/to/python bash all.sh <moves folder>   renders the photos, the masks and the 13 moments of the night, then saves them as the scenes expect
set -e
P=${BLENDER_PY:-python3}; O=$(cd "$1" && pwd); T=$(mktemp -d)
$P crystals.py $T/crystal.png 64 100; $P pans.py cones $T/cones.png 0 64; $P pans.py aerial $T/aerial.png 0 48; $P pans.py mill $T/mill.png .05 64
for s in 0 0.07 0.14 0.21 0.28 0.38 0.5 0.62 0.72 0.79 0.86 0.93 1; do $P pans.py dusk $T/d$s.png $s 32; done
for f in $T/*.png; do ffmpeg -v error -y -i $f -q:v 2 $O/$(basename $f .png).jpg; done
$P pans.py mask_sky $O/mask_sky.png 0 16; $P pans.py mask_water $O/mask_water.png 0 16
