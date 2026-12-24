export SPP=80 W=1080 H=1350
j(){ [ -s ads/$2.png ] || HEAD=$3 python3 ads.py $1 ads/$2.png >ads/$2.log 2>&1; }; export -f j
printf '%s\n' "burst burst" "nine nine" "flat flat" "spill spill" "crate crate" "macro macro" "duo duo" "drip drip" "lineup lineup T-lineup" "lineup es T-es" "lineup ja T-ja" | xargs -P2 -I{} bash -c 'j {}'
