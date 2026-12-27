#!/bin/bash
# pv2.sh <shop> <views, comma separated> [spp] [kinds] : quick look, two halves side by side
cd "$(dirname "$0")"; export SH=$1 KD=${4:-0} RS=${RS:-.7} TH=2; P=../bl/v/bin/python; V=(${2//,/ }); $P mesh.py 2>&1 | grep -v "^$" | tail -3; A=;B=;for i in "${!V[@]}";do ((i%2)) && B+=,${V[$i]} || A+=,${V[$i]};done
timeout 200 $P view.py ${A:1} ${3:-12} 2>&1 | grep "rror" & [ -n "$B" ] && timeout 200 $P view.py ${B:1} ${3:-12} 2>&1 | grep "rror"; wait
$P - "$1" "$2" <<'E'
import sys
from PIL import Image
s,v=sys.argv[1:];I=[Image.open(f'ren/{s}_{k}.png').convert('RGB') for k in v.split(',')];w,h=I[0].size;W=Image.new('RGB',(w*min(2,len(I)),h*((len(I)+1)//2)));[W.paste(i,(j%2*w,j//2*h)) for j,i in enumerate(I)];W.save(f'ren/{s}_sheet.png')
E
