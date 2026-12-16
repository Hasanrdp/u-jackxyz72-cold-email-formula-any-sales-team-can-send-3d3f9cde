"""Cold email formula any sales team can send: fill the {blanks}, send."""

import hashlib
import os

# Pinned so a changed formula fails loudly instead of shipping silently.
EXPECTED_CHARS = 992
EXPECTED_SHA256 = "7118acd817e7a99bf36363785d8b02b2b1ca91dd8f877b27537577602957a324"

ENTRY = """SUBJECT — pick one:
1. {Company} + {Result}?
2. Saw {Trigger} — quick idea
3. How {Peer} cut {Pain}
4. Worth a look, {FirstName}?

EMAIL:
Hi {FirstName},

Saw {Trigger} at {Company} — congrats. When that happens, {Pain}
usually gets expensive fast.

{Product} helps teams like {Peer} get {Result} in {Timeframe},
without {OldWay}. It plugs into what you already use, so there is
nothing to rip out and no team to retrain.

Open to a 12-minute look on Thursday? If it is not relevant,
reply "no" and I will close the loop.

— {YourName}
P.S. {Peer} saw {Metric} in their first {Timeframe} — happy to
show the exact setup, numbers included.

FOLLOW-UP (Day 3) — Subject: Re: {Subject}
{FirstName}, floating this up. Want the 2-minute teardown of how
{Peer} did it, or is {Pain} not a priority this quarter?
Reply "send" and it is yours.

BREAKUP (Day 10):
Should I close your file, {FirstName}? A simple "later" keeps the
door open; silence I will take as no. Either way, thanks for
your time.
"""


def main():
    assert len(ENTRY) == EXPECTED_CHARS <= 1000
    assert hashlib.sha256(ENTRY.encode("utf-8")).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
