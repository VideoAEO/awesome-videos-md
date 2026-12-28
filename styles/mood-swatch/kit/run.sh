# all scenes, 24 fps, 1920x1080
cd "$(dirname "$0")"; O=${1:-$PWD/out}; rm -rf $O; mkdir -p $O
printf '%s\n' "tower 5.0" "yes 2.42" "tangle 5.0" "panels 5.0" "tips 5.0" "boulder 5.1" "end 3.6" | xargs -P 4 -L 1 sh -c 'python3 cap.py "move?$0" $1 '$O'/$0'
