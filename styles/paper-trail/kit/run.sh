cd "$(dirname "$0")"; O=${1:-out}; rm -rf $O; mkdir -p $O
printf '%s\n' "close 5.0" "clip 4.6" "archive 4.6" "case 3.4" "notebook 4.3" "label 4.2" "bubble 3.8" | xargs -P 4 -L 1 sh -c 'python3 cap.py $0 $1 '$O'/$0'
