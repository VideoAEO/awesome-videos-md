# renders every move at full rate: bash run.sh [outdir]
cd "$(dirname "$0")"; O=${1:-out}; rm -rf $O; mkdir -p $O
printf '%s\n' "stacks 3.8" "pileup 5.3" "conduct 6.6" "climb 6.4" "balloons 4.2" "clock 3.6" "slide 3.6" "close 3.4" | xargs -P 4 -L 1 sh -c 'python3 cap.py $0 $1 '$O'/$0'
