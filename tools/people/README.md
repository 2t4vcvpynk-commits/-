# People kit

Builds `public/onope/people/`: faces, hair, clothes and shoes for everyone in the game.

1. `form.py`, `cloth2.py`, `garm.py <m|f> <names>`: dress the body with a cloth solver
2. `heads.py`, `hair.py` / `hs.py`: faces with their expressions, hair cards
3. `all.sh [tex]`: `parts.py`, `shoes.py`, `pack_ppl.py`, then `patch_p.py` puts `ppl.js` into the game page

The body and face shapes start from a CC0 (public domain) human base mesh. Skin, hair, cloth and
patterns are generated here. Nobody is modelled on a real person.

`test_sync.js` plays 150 seconds of a full house with and without the kit; the multiplayer
sync values must be equal.

## Scanned people (`scan/`, `av.js`)

Whole figures from the MIT-licensed Microsoft Rocketbox library (see `public/onope/people/CREDITS.md`).
`scan/full.sh` runs it all: `av.py` (FBX to the game's rest pose, 21 bones, 8 face shapes, 3 levels of detail),
`avt.py` (pictures; `face.py` and `tone.py` do the shape and colour work, `cfg.py` holds the settings per person),
`avg.py` (geometry), `avout.py` (packs into `public/onope/people/`). `av.js` is the part of the game page that shows them.
`Sports_Male_01` (id `sp1`) is the bare man: every head can sit on his neck, since all scans share one picture layout (`avPiece` in the game page).
The older kit above is still used for robes and distant crowds.
