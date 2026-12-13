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


def check(entry: str) -> None:
    # Gate + judge criteria 1-2: 1-160 chars, one exact dollar figure,
    # a named Friday date, and a single concrete reason after the colon.
    assert 1 <= len(entry) <= 160, len(entry)
    assert entry.count("$") == 1, "exactly one dollar figure"
    assert "Friday, Dec 18" in entry, "dated call"
    reason = entry.split(":", 1)[1]
    assert "BoJ" in reason and "1.50%" in reason, "dated catalyst named"
    assert entry.isascii(), "plain ASCII for the UTF-8 gate"


def main() -> None:
    check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
