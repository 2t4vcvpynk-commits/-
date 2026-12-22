# Shop interiors
Each shop is a Blender scene written in Python (`konbini.py`, `super.py`, `salon.py`, `boutique.py`, `ramen.py`).
`run.sh <shop> <lamp samples> <day samples>` meshes it, removes what can never be seen from where one can stand, unwraps and bakes the
light, and writes `public/onope/shop/`. `prints_a.py`/`prints_b.py` draw all labels and posters; `pack.py tile|prt_a|prt_b` packs them.
All goods, names and prints are invented. `STAND` in each scene must agree with `rect`/`obst` of `STORES` in the game.
Looks only: walls, hit boxes and aim blockers live in the game and are the same with and without these files (`test_shops.js`).
