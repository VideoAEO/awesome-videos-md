# bash run.sh <frames dir> [scene ...]   frames are overwritten in place
cd "$(dirname "$0")"; O=${1:-$PWD/frames}; shift; L=${*:-hello title search loop inside sky tags close}
printf '%s\n' $L | xargs -P 4 -I{} python3 cap.py {} $O/{}
