# Shop interiors
Each shop is a Blender scene written in Python (`konbini.py`, `super.py`, `salon.py`, `boutique.py`, `ramen.py`).
`run.sh <shop> <lamp samples> <day samples>` meshes it, removes what can never be seen from where one can stand, unwraps and bakes the
light, and writes `public/onope/shop/`. `prints_a.py`/`prints_b.py` draw all labels and posters; `pack.py tile|prt_a|prt_b` packs them.
All goods, names and prints are invented. `STAND` in each scene must agree with `rect`/`obst` of `STORES` in the game.
Looks only: walls, hit boxes and aim blockers live in the game and are the same with and without these files (`test_shops.js`).

Also made this way: the three ticket halls (`station.py`, SH=sta|stu|ste), their platforms (`plat.py`, SH=pla|plu|ple), the train (`trn.py`) and the
town gym (`gym.py`); prints in `prints_c.py`/`prints_d.py`/`prints_e.py`. `hall.py` photographs a baked ticket hall for its glass front seen from the street
(`town/hall_*`). `tools/signs/ads.html` is the sheet of street posters (`town/ads`).

The interview room (`police.py`), the car park below it (`vbase.py`) and the store room in the back alley (`bpan.py`) are made the same way; prints in
`prints_g.py`/`prints_h.py`. `prints_f.py` is the supermarket's sheet, `prints_k.py` adds the labels of the convenience store's staff room, `pl.py` holds
the drawing helpers. `tools/street` makes the trees, signals, poles and paving of the town.

The laboratory in the campus's research tower: `lab.py` (the room), `prints_j.py` (labels, posters, screens), `yago.py` (the dragonfly nymphs),
`yago_render.sh` (their pictures through the microscope), `lab_pc.js` (the computers' screens close up) and `lab_live.py live|scope|pc`, which writes what
the game itself moves or shows (`shop/yago*`, `shop/lab_pc*`). The nymphs in the dishes, on the microscope and in the white tray belong to the game (`LABN`).
