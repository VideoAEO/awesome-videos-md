# Films every scene, then makes the loops and the joined film:  bash run.sh [out folder]
set -e; cd "$(dirname "$0")"; O=${1:-build}; M=$(ls ../sounds/*.ogg | head -1); mkdir -p $O/films
for g in "grow flood fill" "drop lid beam end"; do for s in $g; do python3 cap.py film $s $O/films/$s.mp4 & done; wait; done
python3 assemble.py $O/films $M $O
