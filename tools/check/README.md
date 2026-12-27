# Checks for public/onope/index.html
Run the server on port 3411 (`PORT=3411 node server.js`), put three@0.128.0 in `node_modules` here (or set THREE_R128 to its three.min.js), make a folder `t/camp`.
- `node syn.js index.html` : syntax (prints nothing when fine)
- `node mf.js index.html <seed> <day> <ticks>` : two phones in lockstep with random players; `bad:null` = no difference. Seeds >= 1000 keep the two close together
- `PL=shop,gym,cab EV=300 RJ=1 node mf_gun.js index.html <seed> <day> <ticks>` : both armed and shooting indoors; `REJOIN same` = a phone that joins again lands on the same state
- `printf '11 1 5000\n' | P=3 bash camp.sh index.html` : many of those at once, logs in `t/camp`
- `node net2.js index.html 40` : two pages over the real relay server
- `node view.js index.html v_day.js out 3` : pictures of chosen places in `t/`
- `LG=ko,en node net2.js index.html 30 1` : the same with each phone in its own language (also for `mf.js`)
