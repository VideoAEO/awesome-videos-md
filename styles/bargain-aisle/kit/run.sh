# renders every scene, four at a time:  bash run.sh <frames dir>
cd "$(dirname "$0")"; O=${1:-$PWD/out}
printf '%s\n' "cart 5" "row 5.4" "ripple 4.9" "callout 4.8" "shelf 4.6" "banners 4.4" "decoy 3.2" "close 3.2" | xargs -P4 -L1 sh -c 'python3 cap.py $0 $1 '"$O"'/$0'
