cd "$(dirname "$0")"; rm -f ren/bake.log
for j in "A lamp $1" "B lamp $1" "A base $2" "B base $2"; do TH=4 ../bl/v/bin/python bake.py $j 2>&1 | grep "baked\|Error\|error" >> ren/bake.log; done; echo ALL >> ren/bake.log
