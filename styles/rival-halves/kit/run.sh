# renders every scene, four at a time:  bash run.sh <frames dir>
cd "$(dirname "$0")"; O=${1:-/tmp/rh-fr}; rm -rf "$O"
printf '%s\n' "toss 4.875 0:2" "toss 4.875 1:2" "world 4.625 0:2" "world 4.625 1:2" "stamp 4.625" "numbers 4.75" "seat 4.375" "pair 3.5" "face 3.5" | xargs -P4 -L1 sh -c 'python3 cap.py $0 $1 '"$O"'/$0 ${2:-0:1}'
