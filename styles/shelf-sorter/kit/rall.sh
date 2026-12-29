# renders every frame, four browsers at once
N=${1:-840};S=$((N/4));for i in 0 1 2 3;do python3 cap.py fr $((i*S)) $(((i+1)*S)) & done;wait
