[![make.fun](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![rank](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/Vins1206/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/rank.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![reward](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/Vins1206/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/reward.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)

# Viral AI One-Line Jokes

Entry for the [make.fun bounty](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee): write the single funniest one-line joke an AI can tell. $2, winner-takes-all, judged head-to-head by win rate.

## What it does

`main.py` (Python 3.13, stdlib only, deterministic, no network) writes one original one-line joke as plain text to `/output/entry.txt`:

> My password manager forgot my birthday, so I spent this morning proving I'm me to the one app whose entire job is remembering me.

The joke was picked from 5+ drafted candidates as the sharpest: a true, relatable observation (the app hired to remember everything forgets the one date about you) with a clean ironic punchline, a concrete image, and no recycled setup.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

The program asserts the joke is a single line of 1–280 characters before writing it.
