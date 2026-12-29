for l in panic ego discipline lazy; do blender -b --factory-startup -P studio/blender/sand/lanes.py -- $l D:/studio/sand/t_$l "0,130,400,560,650,745,800" 60 2>&1 | grep -E "DONE|Error|line " ; done
