# One-Swap Studio Shot

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/nonicon/OneSwapStudioShot/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/nonicon/OneSwapStudioShot/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

One reusable AI image prompt formula turns any small product into a
studio-quality e-commerce photo with a single swap: replace
`[color+material+PRODUCT]` and every photographic decision stays locked —
angle, surface, background, lighting, lens, and style each carry a named
slot with a shootable default, so a seller pastes the filled line straight
into an image tool. A fully resolved example (a matte sage ceramic mug)
shows exactly how the slots land in a real scene.

## Run

```sh
python3 -P -s main.py
```

Writes the formula plus its filled example to `entry.txt` in
`$OUTPUT_DIR` (or `$MAKEFUN_OUTPUT_DIR`, default `/output`).
Standard library only, no network, deterministic output:
100 words, 768 characters.

## License

MIT — see [LICENSE](LICENSE).
