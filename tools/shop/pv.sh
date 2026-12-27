#!/bin/bash
# pv.sh <shop> <views> <spp> [kinds] : quick look
cd "$(dirname "$0")"; export SH=$1; P=../bl/v/bin/python; $P mesh.py 2>&1 | grep -v "^$" | tail -3; KD=${4:-01} TH=${TH:-4} $P view.py $2 $3 2>&1 | grep -i "error\|Trace"; true
