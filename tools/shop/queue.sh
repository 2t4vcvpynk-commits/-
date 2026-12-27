#!/bin/bash
# queue.sh <kit>...: one after the other, each when run.sh is idle
cd "$(dirname "$0")"; B=/tmp/claude-0/s/425343306346/scratchpad/blv/bin/python
for k in "$@"; do while pgrep -f "run.sh kr" >/dev/null; do sleep 2; done; ./run.sh $k 48 24; $B -I $PWD/picbin.py /home/user/-/public/onope/shop/${k}_env.webp 5x5 >> ren/run_$k.log 2>&1; done
