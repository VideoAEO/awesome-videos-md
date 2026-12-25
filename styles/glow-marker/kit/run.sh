# renders every scene; four at a time
cd "$(dirname "$0")"; O=${1:-out}
printf '%s\n' "write 4.4" "punch 3.4" "loop 4.2" "thread 4.2" "shelf 4.2" "lists 4.2" "close 2.6" | xargs -P4 -L1 sh -c 'python3 cap.py $0 $1 '"$O"'/$0'
