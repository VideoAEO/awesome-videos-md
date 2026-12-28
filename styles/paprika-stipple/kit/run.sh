# renders every scene to $1/<scene>/NNNN.jpg (12 drawings a second)
cd "$(dirname "$0")"; O=${1:-$PWD/out}; rm -rf $O; mkdir -p $O
printf '%s\n' "walk 0 3" "walk 3 6" "radio 0 2.5" "radio 2.5 5.25" "mind 0 5" "dabs 0 4.75" "fall 0 2.25" "fall 2.25 4.5" "finish 0 4" "nine 0 3.75" "end 0 3.25" | xargs -P 4 -L 1 sh -c 'python3 cap.py $0 $1 $2 '$O'/$0'
