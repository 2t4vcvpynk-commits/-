# Languages

The game is written, and compared between phones, in Japanese. `public/onope/lang/lang.js` puts the page into the player's language as it is shown, so two phones in one game can use different languages. Signs painted in the town stay Japanese.

- `text.txt` — every text and its English, Chinese and Korean. After an edit: `node tools/lang/build.cjs`.
- New Japanese text in the game needs a line in `text.txt`; without one it is shown in Japanese.
- `tools/check/ln_c.js html lang seed day ticks` plays at random and lists what is still missing; `ln_p.js html lang part` takes pictures of the screens; `ln_m.js` lists the names on the map.
- Text drawn on a canvas is not seen by `lang.js`; pass it through `LNT()`.
