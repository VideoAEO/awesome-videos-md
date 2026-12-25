# films every move, two at a time: bash run.sh <frames dir>
printf '%s\n' "type 5.4" "photo 4.7" "phones 5" "pixels 4.9" "mark 5.3" "button 4.6" "close 3.8" | xargs -P${P:-2} -L1 bash -c 'python3 cap.py $1 $2 '"$1"'/$1' _
