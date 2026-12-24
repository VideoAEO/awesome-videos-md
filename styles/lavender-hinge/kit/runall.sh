# The whole render, in order. About two and a half hours on 4 processor cores; finished frames are skipped if you stop and restart.
export PCT=125 SPP=18
for s in word thin unfold lens pair; do ../bv/bin/python shots.py $s ../out/r/$s; done
SPP=9 PCT=100 ../bv/bin/python field.py ../out/field 0-54
../bv/bin/python grade.py ../out/field ../out/fieldg
for s in dive valley; do ../bv/bin/python shots.py $s ../out/r/$s; done
echo ALLDONE
