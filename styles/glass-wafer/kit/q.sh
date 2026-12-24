cd "$(dirname "$0")"; P=${PY:-python3}; export TH=2; unset CAMS
if [ $1 = a ]; then SPP=16 $P scenes.py inside glass fr/glass 0 118 2; SPP=18 $P scenes.py dawn - fr/dawn 0 84 2
else SPP=24 $P scenes.py launch - fr/launch 0 119; SPP=20 $P scenes.py inside solid fr/solid 82 166 2; SPP=20 $P scenes.py pose - fr/pose 42 63; SPP=20 $P scenes.py pose - fr/pose 93 114; SPP=20 $P scenes.py pose - fr/pose 0 40 2; SPP=20 $P scenes.py pose - fr/pose 64 92 2;SPP=20 $P scenes.py pose - fr/pose 116 158 2; SPP=18 $P scenes.py dawn - fr/dawn 86 128 2; fi
