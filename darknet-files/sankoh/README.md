# Foday Sankoh: The Diamond That Bought an Army

Source for the Darknet Files video (1920x1080) and five reels (1080x1920).

- `script.json` narration text by chapter and reel
- `vo.py`, `align.py` narration and word timings (`vo/`)
- `geo.py` map outlines from Natural Earth (public domain)
- `src/gl.js` 3D scenes, `src/lib.js` type and cards, `src/shots.js` chapter shot lists, `src/reels.js` reel shot lists
- `score.py` music, effects and voice mix

Build order: `vo_all.sh`, `align.py`, `geo.py`, `build.sh`, `pv.sh <names>` (preview), `render.sh`, `score.py <name>`, `enc.sh <name>`.
Rendered videos are not stored in git.
