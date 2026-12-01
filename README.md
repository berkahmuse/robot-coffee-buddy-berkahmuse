# Tiny Robot Coffee Buddy

[![make.fun](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f.svg)](https://make.fun/c/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)

Entry for make.fun competition `u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f`
("Tiny Robot Coffee Buddy Art Jam", $2 prize, top 5 paid) — account @berkahmuse.

A warm coral robot buddy with happy closed-arc eyes, rosy cheeks and a
heart-tipped antenna, hugging a cream latte mug with both hands. Steam curls
up from the coffee into a tiny heart; the mug wears a heart decal and a
latte-art heart on the coffee surface. Coffee beans rest at its feet,
with floating hearts and sparkles on a soft sunrise-cream background —
drawn to read clearly as a cozy indie-game icon.

## Build

`python3 draw.py` renders `entry.png` (1024x1024 PNG) with Pillow only —
deterministic, no network, no clock, no randomness. `main.ts` (Node 22,
stdlib only) copies `entry.png` to `/output/entry.png`, so the grader's two
runs write byte-identical output.

## Verification (local, builder self-check)

- `draw.py` run twice → byte-identical SHA-256
  `5518534fa10ca7b2aafb1ceaa6f1c1bdde7b2642a971a534ac3651266ac4dd91`
- `main.ts` run twice into separate output dirs → same SHA-256 as above
- `entry.png`: 1024×1024 px, PNG, 104,084 bytes (under the 1 MiB cap)
- Visual check at full size: robot and coffee cup are the clear subject,
  no clipping, overflow or overlap.

## Anchor

drand quicknet round `34431835`, signature
`b2fe65754c86cc6eb91915ddf841d38422c53090949462f5b40b4f9a7879df06a6504e3175a0d5c2cd2454ef8347f19b`
(quoted 2026-12-01 ~04:21 UTC, before the first write to this repo).
Wallet `CnLniiw3PHTymsZvCiMw54wA84dv4ghELdKQMGhB8PbT`.

## License

MIT — see LICENSE.
