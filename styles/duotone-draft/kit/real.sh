cd "${WORK:-$PWD}/k"; B=${BLENDER_PY:-python3}   # the Python that has bpy
$B board.py real ../fr/br 46 119 1 .75 14
$B loop.py real ../fr/pr 0 121 1 .75 14
$B lens.py real ../fr/lr 120 224 1 .75 14
$B wheel.py real ../fr/tr 57 207 1 .75 14
$B valley.py real ../fr/vr 76 214 1 .75 12
