# Renders every scene and joins the film: PY=/path/to/blender/python O=frames bash all.sh
# O must hold your presenter frames in O/face/ first (see README.md).
export SC=${SC:-1} SPP=${SPP:-14} TH=${TH:-1}; PY=${PY:-python3}; O=${O:-frames}; mkdir -p "$O/film"
[ -d "$O/face" ] || { echo "put presenter frames in $O/face first"; exit 1; }
for s in coins marker doc dial desk; do $PY $s.py "$O/$s" & done; wait
$PY coins.py "$O/clean" 0.4                    # one clean frame of the candle, used by fixcoins.py
SPP=32 $PY board.py "$O/board"; SPP=40 $PY photo.py "$O/photo.png"
python3 fixcoins.py "$O"
for m in desk board close; do python3 flat.py $m "$O" "$O/film/$m"; done
mv "$O/o-coins" "$O/film/coins"; for m in marker doc dial; do cp -r "$O/$m" "$O/film/$m"; done
python3 assemble.py "$O/film" out
