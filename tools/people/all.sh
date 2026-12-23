# parts + shoes + pack + patched test page
P=../bl/v/bin/python
for s in m f; do ($P parts.py $s > pa_$s.log 2>&1 && $P shoes.py $s >> pa_$s.log 2>&1) & done; wait
$P pack_ppl.py ${1:-fold} geo > pk.log 2>&1
cp ../shop/index_r.html ../shop/index_p.html; python3 patch_p.py ../shop/index_p.html; echo ALLDONE >> pk.log
