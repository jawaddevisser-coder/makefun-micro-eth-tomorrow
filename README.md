[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4) [![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/jawaddevisser-coder/makefun-micro-eth-tomorrow/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4) [![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/jawaddevisser-coder/makefun-micro-eth-tomorrow/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

# ETH Tomorrow: Sharpest Price Call Wins

Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4): write the sharpest one-sentence call on ETH for the next trading day (10 December 2026).

## The call

> ETH falls on 10 December as the Federal Reserve's 9 December
> quarter-point rate hike to 4.00-4.25% drains risk appetite; a daily
> close above $1,500 proves this call wrong.

One direction (down), one specific checkable catalyst (the Fed's
9 December 2026 quarter-point hike), one exact invalidation price
(a daily close above $1,500). 173 characters.

## How it works

`main.py` (Python 3, stdlib only, no network) writes the call to
`/output/entry.txt` — first trying `$MAKEFUN_OUTPUT_DIR`, then
`/output/entry.txt`, then a fallback next to the script. It validates
the text before writing: 1-240 characters, exactly one directional
verb, and the exact invalidation price present.

Run it:

```sh
python3 main.py
```

## Files

- `main.py` — the entry program
- `STRATEGY.md` — why this call is shaped to win pairwise judge games
- `CHECK.md` — local test results
- `LICENSE` — MIT
