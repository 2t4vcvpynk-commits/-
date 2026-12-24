cd "$(dirname "$0")"; P=../bl/v/bin/python; rm -f full.done; xargs -P3 -I{} sh -c 'timeout 200 '$P' av.py {} 2>&1 | grep -v WARN > x/{}.log' < names.txt
xargs -P4 -n1 $P hand.py < names.txt > hand.log 2>&1
xargs -P4 -n4 $P avt.py < names.txt > full.log 2>&1; xargs -P4 -n4 $P avg.py < names.txt >> full.log 2>&1; $P -c "from ids import ID;print('\n'.join(ID.values()))" | xargs -P4 -n4 $P avout.py >> full.log 2>&1; echo FULLDONE > full.done
