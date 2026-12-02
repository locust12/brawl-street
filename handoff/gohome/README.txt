GOHOME, live on brawlstreet.lol since 2 Dec 2026 (page dpl_Ed1ghzdFYS7wyaNXQ4waPXxAiC4d, server engine v1-026c627540f85149).
These were patched onto the DEPLOYED bundle from the second laptop, so the source tree does not have them yet.
The next build from the source will undo GOHOME unless these go into src/ first:

1. patch-slam.py   GOHOME = SLAM's whole kit + BRICK HOUSE kept as down special (no Kirby moves).
2. patch-gohome-kit.py js   the house kit: FOUNDATION CRACK, CHIMNEY SHOT, FORECLOSURE (Kor), KNOCK KNOCK, DOOR SLAM,
   BACK DOOR, SMOKE STACK, WELCOME MAT, SHINGLE SHOT (air neutral special). Removes the old mallet + inhale kit for good.
3. patch-gohome-kit.py 3d   draws the thrown roof brick (game3d).
4. Assets: gohome_glb.wasm, gohome_tex.jpg (Kor-style rigged model), gohome_cut_v2.webp -> assets/gohome_cut.webp,
   th-gohome-v2.webp -> assets/th/gohome.webp. Delete gohome_nrm / gohome_orm.

The scripts match text in the built bundle; every anchor string also lives in one src/ file, so apply each replacement
to the src file that contains it, rebuild, and check NetSim.digest() == the server engine digest before deploying.
Bench: 24 fights vs SLAM = 12-12, 0 errors.
