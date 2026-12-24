# renders every picture and clip the film uses. BLENDER_PY = a Python that has bpy
mkdir -p px
$BLENDER_PY board.py studio white still px/studio-white.png 960 720 96
for s in street air steps wheel rail tunnel; do for k in white colour; do $BLENDER_PY board.py $s $k still px/$s-$k.png 960 720 80; done; done
for c in tunnel air street; do $BLENDER_PY board.py $c colour clip px/$c 0 69 $([ $c = tunnel ] && echo 10 || echo 20); done
