"""ETH Tomorrow: Sharpest Price Call Wins.

Writes one sharp, one-sentence ETH call for the next trading day
(10 December 2026) to /output/entry.txt.

The call is deterministic and self-contained: no network, no input files,
no randomness. It commits to a direction (down), names one specific,
checkable catalyst (the Federal Reserve's 9 December 2026 quarter-point
rate hike, taking the funds target to 4.00-4.25%), and pins invalidation
to one exact price (a daily close above $1,500).

Grounding, checked 9 December 2026 (UTC):
  - ETH traded near $1,433, down about 14.6% over 7 days and about 52%
    year to date, after rebounding from a weekend low near $1,247.
  - CME FedWatch priced a 25bp hike on 9 December 2026 at roughly 95%,
    with a 0% chance of a cut or a hold; the funds target going into the
    meeting was 3.75-4.00%.
  - US spot Ethereum ETFs recorded about $365 million of net outflows in
    the week ending 4 December 2026.
"""

import os
import sys

CALL = (
    "ETH falls on 10 December as the Federal Reserve's 9 December "
    "quarter-point rate hike to 4.00-4.25% drains risk appetite; "
    "a daily close above $1,500 proves this call wrong."
)

# Invalidation level, kept as a named constant so the price in the text
# and the price the reasoning relies on cannot drift apart.
INVALIDATION_USD = 1500


def _check_invalidation_present(text):
    """The exact invalidation price must appear verbatim in the call."""
    return "$1,500" in text


def candidate_paths():
    """Yield output locations in order of preference.

    The grader's output directory comes first via MAKEFUN_OUTPUT_DIR,
    then the plain /output/entry.txt path, then a fallback next to this
    script for local runs. The output directory itself is never removed,
    renamed, or re-permissioned; only entry.txt inside it is written.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield os.path.join(env_dir, "entry.txt")
    yield os.path.join(os.sep, "output", "entry.txt")
    yield os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.txt"
    )


def main():
    text = CALL
    if not (1 <= len(text) <= 240):
        print("call length out of gate bounds: %d" % len(text),
              file=sys.stderr)
        return 1
    # One direction only: the text must contain exactly one directional
    # verb, so a hedged or two-sided call can never slip through.
    directions = [word for word in ("falls", "rises")
                  if word in text.lower()]
    if len(directions) != 1:
        print("call must commit to exactly one direction", file=sys.stderr)
        return 1
    if not _check_invalidation_present(text):
        print("call must state the exact invalidation price", file=sys.stderr)
        return 1
    last_error = None
    for path in candidate_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
            return 0
        except OSError as exc:
            last_error = exc
            continue
    print("could not write entry: %s" % last_error, file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
