# Renders everything duel.js needs into r/ (about an hour on 4 cores). bash all.sh
P="python3 duel.py"; mkdir -p r
for s in standAB closeA closeB macro race end empty; do $P $s still r/$s.png 100 40; done
mkdir -p r/standAB-m; $P standAB mask r/standAB-m 100 24 0:1; python3 standa.py
for s in race closeA closeB end macro; do mkdir -p r/$s r/$s-m; n=12; [ $s = end ] && n=6; $P $s anim r/$s 100 16 0:$n; [ $s = macro ] || $P $s mask r/$s-m 100 16 0:$n; done
