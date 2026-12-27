# Profile card

- `fonts.py <out>`: cuts the six OFL display faces (npm `@fontsource/*`) into pages of 256 characters; the game loads only the pages a name needs
- `v_backdrops.js` (with `../check/view.js`, `K=a..e`) photographs the backdrops inside the game, `backdrops.py` adds glow and blur and writes `tex/pc_*.webp`
- `titlefont.py`: the small lettering file of the title and the editor
