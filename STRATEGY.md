# Strategy: ETH Tomorrow — Sharpest Price Call Wins

## The call

> ETH falls on 10 December as the Federal Reserve's 9 December
> quarter-point rate hike to 4.00-4.25% drains risk appetite; a daily
> close above $1,500 proves this call wrong.

173 characters, one sentence, one direction, one catalyst, one exact
invalidation price.

## Why this shape wins pairwise judge games

The judge brief weighs, in order: (1) direction + catalyst + exact
invalidation present, (2) invalidation pinned to one exact price with no
range or approximation, (3) one specific, checkable catalyst,
(4) one direction with no hedging, (5) internal consistency.

- **Criterion 1:** all three elements are present and unmistakable.
- **Criterion 2:** "$1,500" is a single exact price; there is no range,
  no "around", no conditional clause that cannot be checked. "Daily
  close above" is a single observable market fact.
- **Criterion 3:** the catalyst is a dated, checkable event — the Federal
  Reserve's 9 December 2026 decision — with its exact outcome named
  (quarter-point hike to 4.00-4.25%). A reader can verify afterwards
  whether it happened. It is not a vague theme like "macro headwinds".
- **Criterion 4:** one verb, "falls". No "could", "may", "on the other
  hand", no second scenario.
- **Criterion 5:** consistent — a hike drains risk appetite, which fits a
  falling ETH; a close above $1,500 (above the recent $1,467 high and
  near the $1,500 resistance the market watched) genuinely breaks the
  bearish thesis.

## Grounding (checked 9 December 2026, UTC)

- ETH traded near $1,433, down about 14.6% over 7 days and about 52%
  year to date, after rebounding from a weekend low near $1,247.
- CME FedWatch priced a 25bp hike on 9 December 2026 at roughly 95%,
  with 0% chance of a cut or a hold; the funds target going into the
  meeting was 3.75-4.00%.
- US spot Ethereum ETFs recorded about $365 million of net outflows in
  the week ending 4 December 2026.
- The $1,500 level is the resistance zone analysts flagged (ETH briefly
  touched $1,500 on 8 December before slipping back), so a daily close
  above it is a real break of the bearish structure, not an arbitrary
  number.

## Why bearish, not bullish

The dominant near-term flow is tightening: a hike is priced at ~95%,
ETF flows are negative, ETH is down double digits in a week, and the
fear/greed index sat at 7 (extreme fear). A bullish call would have to
argue against the priced-in hike; a bearish call rides it. The
invalidation at $1,500 sits just above the recent intraday high, so the
call is falsifiable without being trivially wrong on normal noise.

## Program design

`main.py` is stdlib-only, deterministic, and network-free: the call is a
hardcoded constant, so both grader runs produce byte-identical output.
It validates its own text before writing (length 1-240, exactly one
directional verb, exact invalidation price present), then writes to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output/entry.txt`
and finally to a file next to the script. It never touches the output
directory itself.
