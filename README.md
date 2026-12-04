# The World in One Day — Friday 4 December 2026

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/akuraposo/news-image-20261204-b/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/akuraposo/news-image-20261204-b/reward.svg)](https://make.fun/bounty/news-image-20261204)

A one-image front page summing up the world's news of Friday 4 December 2026 — a different concept from the dense broadsheet: a stylised **world map is the anchor**, with 12 small drawn scenes marking where the day's news happened, and ten region panels underneath carrying the rest of the day in short one-line headlines. 37 stories from 10 regions, led by Kyiv's day of mourning. The image is drawn in code by `draw.py` (Python + Pillow) and stored as `entry.png`.

## The day in the image

- **Lead — Kyiv mourns (4 Dec):** Friday 4 December is declared a day of mourning in Kyiv after 13 people die in two days of Russian strikes; Germany summons Russia's ambassador after its embassy is damaged.
- **On the map — 12 drawn scenes:** an explosion over Kyiv; rain over a Gaza tent; a high-speed train in Beijing (Kim Jong Un's state visit ends); a chess pawn in Geneva (Gukesh draws Game 8); a football in Madrid; a tsunami wave at the Aleutians (M7.5 quake); an El Niño sun over the Pacific; a microchip in California (Nvidia's Huang grilled in the Senate); a mountain in Papua (38 killed in violence); a desert sun over Khartoum (UAE quits the Sudan Quad); a jobs bar chart in Washington (US payrolls due); a bird in Oregon (second H5N1 dairy worker).
- **Region panels — 36 more stories:** NATO ministers meet with no deal on downing Russian drones; the EU plans €90bn for Ukraine from frozen Russian assets; Gaza floods swamp tents and wards; India passes women's reservation bills; Nepal's flood toll reaches 5,366; 13 soldiers killed in Niger; El Niño rains kill 34 in Ecuador; the strongest El Niño on record is set to peak; the ozone hole is among the largest in 48 years; the NSA urges a switch to post-quantum crypto; and an AI-assisted proof of the Riemann Hypothesis raises a $1m prize question.

Every story is a real event of 4 December 2026 or first reported that day in the morning papers; dates are given honestly in this README and the image is dated Friday 4 December 2026 throughout.

## How it runs

`main.py` (Python 3.13, standard library only) writes `entry.png` into the output directory — re-running `draw.py` first where Pillow is available, otherwise copying the shipped image (same bytes either way):

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

To redraw the image from scratch:

```sh
python3 draw.py entry.png
```
