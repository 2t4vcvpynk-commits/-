# People kit

Builds `public/onope/people/`: faces, hair, clothes and shoes for everyone in the game.

1. `form.py`, `cloth2.py`, `garm.py <m|f> <names>`: dress the body with a cloth solver
2. `heads.py`, `hair.py` / `hs.py`: faces with their expressions, hair cards
3. `all.sh [tex]`: `parts.py`, `shoes.py`, `pack_ppl.py`, then `patch_p.py` puts `ppl.js` into the game page

The body and face shapes start from a CC0 (public domain) human base mesh. Skin, hair, cloth and
patterns are generated here. Nobody is modelled on a real person.

`test_sync.js` plays 150 seconds of a full house with and without the kit; the multiplayer
sync values must be equal.
