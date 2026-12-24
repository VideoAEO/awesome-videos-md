export SPP=80 W=1080 H=1350
h(){ [ -s ads/$1.png ] || { TOP=.36 HEAD=T-$1 python3 ads.py lineup ads/$1-top.png >ads/$1.log 2>&1; python3 - $1 <<'P'
import sys,cv2
k=sys.argv[1]; a=cv2.imread('ads/lineup.png'); b=cv2.imread(f'ads/{k}-top.png'); n=int(1350*.355); a[:n]=b[:n]; cv2.imwrite(f'ads/{k}.png',a)
P
}; }; export -f h
q(){ W=1920 H=1080 SPP=72 PRESS=$(python3 -c "print($1/5)") python3 sets.py key ads/key$1.png >ads/key$1.log 2>&1; }; export -f q
while [ ! -s ads/lineup.png ] || pgrep -f run.sh >/dev/null; do sleep 3; done
(printf 'h %s\n' fr de pt; printf 'q %s\n' 0 1 2 3 4 5) | xargs -P2 -I{} bash -c '{}'
W=2560 H=1440 SPP=80 python3 sets.py wall ads/wall.png >ads/wall.log 2>&1
grep -l Error ads/*.log; ls ads/*.png | wc -l
