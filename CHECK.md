# CHECK.md — local test results (9 December 2026)

Entry: `main.py` (Python 3, stdlib only, no network, deterministic).

## Output

`entry.txt` (171 bytes, 171 characters, within the 1-240 gate):

> ETH falls on 10 December as the Federal Reserve's 9 December
> quarter-point rate hike to 4.00-4.25% drains risk appetite; a daily
> close above $1,500 proves this call wrong.

## Tests run

1. Copy of the entry (read-only) run as user `nobody` from cwd `/`
   with `MAKEFUN_OUTPUT_DIR` set, twice to the same output directory:
   both runs exit 0, outputs byte-identical (`cmp` clean).
2. Same run inside a network namespace with no network (`unshare -n`):
   exit 0, output byte-identical to the networked runs.
3. `python3 -c "ast.parse(...)"`: syntax OK.
4. Gate self-checks in `main.py`: length 171 (1-240), exactly one
   directional verb ("falls"), exact invalidation price "$1,500"
   present verbatim.
5. No occurrence of the owner's personal name in any shipped file
   (`grep` count 0 in main.py, README.md, STRATEGY.md).

## Freshness

`.makefun/freshness.json`: 287 bytes, drand quicknet round 34660098,
signature 8ce6d2289dc735363db464f325d520efd9b2b98cce22f0e2712ab9e1ec83530bab4592a1bf836d483709a2e61e6f8a37,
wallet 9RczDY3e7sV6YEusSVXdZwgVMAfCP1wSFXiP9ZXqVegv.
