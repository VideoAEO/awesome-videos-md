# bash run.sh [outdir]   films every move, four at a time
cd "$(dirname "$0")"; O=${1:-$PWD/out}; mkdir -p $O
printf '%s\n' "reveal 4.6" "orchard 4.4" "stall 4.2" "lake 4.6" "word 4.2" "door 4.6" "close 4.2" | xargs -P 4 -L 1 sh -c 'python3 cap.py $0 $1 '$O'/$0'
