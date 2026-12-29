# Shop interiors
Each shop is a Blender scene written in Python (`konbini.py`, `super.py`, `salon.py`, `boutique.py`, `ramen.py`).
`run.sh <shop> <lamp samples> <day samples>` meshes it, removes what can never be seen from where one can stand, unwraps and bakes the
light, and writes `public/onope/shop/`. `prints_a.py`/`prints_b.py` draw all labels and posters; `pack.py tile|prt_a|prt_b` packs them.
All goods, names and prints are invented. `STAND` in each scene must agree with `rect`/`obst` of `STORES` in the game.
Looks only: walls, hit boxes and aim blockers live in the game and are the same with and without these files (`test_shops.js`).

Also made this way: the three ticket halls (`station.py`, SH=sta|stu|ste|stk), their platforms (`plat.py`, SH=pla|plu|ple|plk), the train (`trn.py`) and the
town gym (`gym.py`); prints in `prints_c.py`/`prints_d.py`/`prints_e.py`. `hall.py` photographs a baked ticket hall for its glass front seen from the street
(`town/hall_*`). `tools/signs/ads.html` is the sheet of street posters (`town/ads`).

The interview room (`police.py`, prints in `prints_g.py`) is made the same way, and so is the vault behind the junk shop in the last railway arch: `arms.py`
(SH=arms), prints in `prints_m.py` (drawn with `Q=3` in `pl.py`), its own brick `bric.py`. `picbin.py <webp> 5x5` turns a plain picture (`*_env.webp`) into the
GPU's format; `shop/cctv.webp` are three evening views of the town for the dealer's screens. `envpack.py` belongs in `../bl/`. `prints_f.py` is the supermarket's sheet, `prints_k.py` adds the labels of the convenience store's staff room, `pl.py` holds
the drawing helpers. `tools/street` makes the trees, signals, poles and paving of the town.

The laboratory in the campus's research tower: `lab.py` (the room), `prints_j.py` (labels, posters, screens), `yago.py` (the dragonfly nymphs),
`yago_render.sh` (their pictures through the microscope), `lab_pc.js` (the computers' screens close up) and `lab_live.py live|scope|pc`, which writes what
the game itself moves or shows (`shop/yago*`, `shop/lab_pc*`). The nymphs in the dishes, on the microscope and in the white tray belong to the game (`LABN`).

The airport beyond East Minato: `apt.py` (the hall with check-in and security), `apg.py` (the lounge at gate 2), `cab.py` (the cabin), all on `apcom.py`
(the shared materials and helpers) with the atlas `prints_p.py`. What is seen through their windows (the field, the jet, the city, the clouds) is drawn by the game (`apWorld`).

Aldenmoor, the grey hill town at the end of the other flight: `edt.py` + `edt2.py` (the town; `edplan.py` its streets and heights, `edlib.py` houses, lamps, ivy), `eda.py`
(the airfield), `eds.py` (the football ground), prints in `prints_t.py`, ground and stone in `tex_ed.py`. `ednet.py`/`edgrid.py` write where one can walk (the game slides along
those edges and takes the height of the floor from them), `runed.sh` does it all, and `eds_fix.py <in> <out>` afterwards moves one flood tower out of the lane, closes three
gaps in its walls and lights the centre circle. The people, the match (`epTick`), the crowd (one jointed figure drawn many times, `EPVS`) and the flights belong to the game.
Its lettering: Caudex, Cinzel, UnifrakturCook, IM Fell English (and Italic, SC), Alfa Slab One, all under the SIL Open Font License; only pictures of the letters are shipped.
