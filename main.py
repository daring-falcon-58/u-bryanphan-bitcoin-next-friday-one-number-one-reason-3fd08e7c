"""Bitcoin Next Friday: one number, one reason.

Anchors (fetched 2026-12-13 ~01:24Z): Coinbase BTC-USD $47,773.27;
Dec 12 high $48,291, Dec 9 high $51,134, Dec 11 low $45,617.
The BoJ meets Dec 17-18; all 70 economists in the Dec 1-9 Reuters
poll expect a hike to 1.50%, so the move is priced in before Friday.
$49,040 sits above the Dec 12 high, below the $50,000 supply shelf,
about 2.7% over spot -- a relief-covering print, not a breakout call.
"""

import os

ENTRY = (
    "BTC $49,040 on Friday, Dec 18: all 70 polled economists expect "
    "the BoJ to hike to 1.50% that day, so the priced-in print "
    "triggers relief short-covering."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
