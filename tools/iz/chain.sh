cd "$(dirname "$0")"; P=../bl/v/bin/python
while ! grep -q ALL ren/bake.log; do sleep 3; done
TH=4 $P probe.py ${1:-16} > ren/probe.log 2>&1; ($P envpack.py; $P pack.py lm; $P export.py) > ren/pack.log 2>&1; echo CHAINDONE >> ren/pack.log
