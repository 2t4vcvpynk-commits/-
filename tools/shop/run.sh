#!/bin/bash
# run.sh <shop> <samples lamps> <samples day> : everything from the scene to the files of the game
cd "$(dirname "$0")"; set -- $1 $(($2>48?48:$2)) $(($3>24?24:$3)); export SH=$1; P=../bl/v/bin/python; L=ren/run_$1.log; : > $L
$P mesh.py >> $L 2>&1 && $P cull.py >> $L 2>&1 && $P atlas.py >> $L 2>&1 && for j in "lamp $2" "day $3"; do $P bake.py $j 2>&1 | grep "baked\|rror" >> $L; done && $P probe.py 48 2>&1 | grep -i error >> $L; ($P pack.py lm env; $P export.py) >> $L 2>&1; echo RUNDONE >> $L
