# renders every scene at 60 fps, four at a time:  bash run.sh <frames dir> [scene ...]
cd "$(dirname "$0")"; O=${1:-$PWD/out}; shift
S="wake 5.0
title 4.0
rollcall 6.2
lure 5.4
alarm 4.4
bloom 5.4
close 3.2"
[ -n "$1" ] && S=$(echo "$S" | grep -E "^($(echo $* | tr ' ' '|')) ")
echo "$S" | while read m d; do rm -rf "$O/$m"; n=$(python3 -c "print(round($d*60))"); for a in $(seq 0 60 $((n-1))); do b=$((a+60)); [ $b -gt $n ] && b=$n; echo "$m $d $O/$m $a:$b"; done; done | xargs -P4 -L1 python3 cap.py
