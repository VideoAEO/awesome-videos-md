#!/bin/sh
# Renders every 3D picture and scene. Run from inside kit/.
#   BLENDER_PY=/path/to/python sh render.sh          the real thing (an hour or more on four cores)
#   BLENDER_PY=/path/to/python sh render.sh quick    small and rough, a few minutes
# BLENDER_PY is a Python 3.13 that has bpy, opencv-python-headless, numpy and pillow.
set -e
PY=${BLENDER_PY:-python3}
if [ "$1" = quick ]; then W=320 H=180 S=6 SW=400 SH=225 SS=8; else W=1280 H=720 S=24 SW=1600 SH=900 SS=64; fi
cd blender; mkdir -p n ../tex ../f ../pk
# pencil drawings, made from the 3D shapes
$PY film.py normals n $SW $SH 16 0 1
$PY film.py lone n 1000 1000 16 0 6
$PY sketch.py
# the shelf: room light, then each lamp alone
$PY film.py shelf ../f/shelf $SW $SH $SS -1 5
$PY shelf_lights.py
# plain product shots for the wall, then the 16 finished pictures
$PY film.py packs ../pk 330 420 32 0 24
$PY clean.py
$PY pics.py ../f/pics $W $H $((S*5/3)) 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16
# moving scenes: name, first frame, last frame
for x in "key 0 31" "bench 0 86" "paper 0 43" "cord 0 37" "bulb 0 37"; do set -- $x; $PY film.py $1 ../f/$1 $W $H $S $2 $3; done
