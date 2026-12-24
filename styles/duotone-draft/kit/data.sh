cd "${WORK:-$PWD}/k"; B=${BLENDER_PY:-python3}   # the Python that has bpy
$B board.py data ../fr/bd 0 76 1 1
$B loop.py data ../fr/pd 96 150 1 1
$B lens.py data ../fr/ld 0 153 1 1
NOGLASS=1 $B lens.py data ../fr/ln 0 153 1 1
$B wheel.py data ../fr/td 0 88 1 1
$B wheel.py data ../fr/td 176 244 1 1
$B valley.py data ../fr/vd 0 112 1 1
$B valley.py data ../fr/vh 74 216 1 .4
