[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/setanala/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/setanala/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# THE WORLD IN ONE DAY — 27 November 2026

One image that sums up the world news of **Friday, 27 November 2026**,
built for the make.fun bounty
[news-image-20261127](https://make.fun/bounty/news-image-20261127).

The entry is a dark infographic poster: a giant date line over six story
cards, each anchored by the day's key number —

| # | Number | Story |
|---|--------|-------|
| 1 | **G20** | Trump tells Putin to pull back all military aggression in Europe — and says Putin "certainly can" attend the G20 in Florida, Dec 14–15 |
| 2 | **113** | Zelensky warns Russia is completing preparations for a massive strike on energy and life-support systems, after an overnight barrage of ballistic missiles and 113 drones |
| 3 | **€45B** | The EU's €45 billion loan for Ukraine stalls: 24 of 27 member states back it, but Hungary, Slovakia and Czechia block a final agreement |
| 4 | **65/130** | New Zealand's ruling coalition ends the final count one seat short — 65 of 130 — so the Opportunity Party (7 seats) holds the balance of power |
| 5 | **980K** | A Thanksgiving storm pushes US power outages past 980,000 and postpones Macy's 100th Thanksgiving parade for the first time in its history |
| 6 | **31** | 31 US lawmakers (14 senators, 17 House members, bipartisan) urge Trump to rescind Putin's G20 invitation; the Kremlin says no decision has been made |

Every figure was cross-checked against at least two independent reports
of the day (Reuters, AP and other wire coverage of 26–27 November 2026).

## How it works

- `main.ts` — the entry program. It copies the shipped `entry.png` to
  `/output/entry.png` (or to `$MAKEFUN_OUTPUT_DIR`, or to a directory
  passed as an argument), byte for byte, with no network access,
  identically on every run.
- `compose.py` — the poster generator (Python + Pillow). Pure programmatic
  drawing — gradient background, typography and cards — with no randomness
  and no timestamps, so re-running it reproduces `entry.png` exactly.
- `entry.png` — the poster itself: 1024 × 1024 PNG (limit 1 MiB).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
# -> out/entry.png, byte-identical to the shipped entry.png

python3 compose.py   # regenerate entry.png from the story data
```

## License

MIT — see `LICENSE`.
