#!/bin/bash
# after mesh+cull: atlas, bakes, files
cd "$(dirname "$0")"; export SH=$1 LMR=$4; P=../bl/v/bin/python; L=ren/run_$1.log
$P atlas.py >> $L 2>&1; echo ATLASDONE >> $L; for j in "lamp $2" "day $3"; do $P bake.py $j 2>&1 | grep "baked\|rror" >> $L; done; $P probe.py 48 2>&1 | grep -i error >> $L; ($P pack.py lm env; $P export.py) >> $L 2>&1; echo RUNDONE >> $L
