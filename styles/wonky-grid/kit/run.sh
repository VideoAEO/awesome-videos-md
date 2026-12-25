# renders every scene, four at a time:  bash run.sh <frames dir>
cd "$(dirname "$0")"; O=${1:-/tmp/wg-frames}; rm -rf "$O"
printf '%s\n' "sketch 4.7" "chart 5.2" "stickers 4.6" "lettering 4.3" "typed 3.6" "labels 4.2" "slice 3.2" "close 3.2" | xargs -P4 -L1 sh -c 'python3 cap.py $0 $1 '"$O"'/$0'
