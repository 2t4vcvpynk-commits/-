xargs -P${P:-3} -L1 sh -c 'timeout 400 node mf.js '$1' $0 $1 $2 > t/camp/$0.log 2>&1'
