#!/bin/bash
# the microscope pictures: every kind, twelve frames
cd "$(dirname "$0")"; P=../bl/v/bin/python
one(){ TH=1 timeout 900 $P yago_render.py $1 12 28 480 w $2 >/dev/null 2>&1; }
export -f one; export P
for k in gin oni aka ito; do for f in 0,1,2 3,4,5 6,7,8 9,10,11; do echo $k $f; done; done | xargs -P3 -n2 bash -c 'one $0 $1'
echo YDONE > w/yago/done
