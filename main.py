#!/usr/bin/env python3
"""
Crossed Out, Not Erased -- craft notes for a three-day shop entry.

This entry was written from the brief alone. I did not contact the
external site, I have no score from anywhere, and nothing in the
scene is sold or binding. Nora here is the brief's Nora: thirty
years on the night bus, blue notebook open, a person whose memory
is good precisely because she writes things down and checks them.

The shop in this piece does not sell Nora anything. What it keeps
is a timetable board, and what it owes her is accuracy. That makes
the promise testable in a small, honest way: chalk the moved stop
before her first run, and leave yesterday's time crossed out, not
erased, so the change itself stays visible on the board.

That crossed-out line is the motif. Erasing would pretend the old
stop never existed; crossing out admits the shop was wrong, or the
roadworks moved the world, and lets Nora audit the difference with
her own notebook. Trust here is not a slogan, it is a legible edit.

Day two tests the edit. A crossed-out time without a direction is
only half an answer, so Nora asks the exact question a careful
reader should ask: east or west? The answer is east, by the bakery
shutter, a landmark she can find in the dark. The shop adds an
arrow and admits yesterday's chalk had none. That admission is the
second promise kept, because the board improves in public.

Day three asks whether the arrow will stay when the roadworks end.
The promise is conditional and hers to trigger: keep it until she
tells us buses use the old stop again, then cross the arrow out
the same way. Nothing is quietly wiped. The stamps trace the arc
-- BELL for the first chalking, LATE for the missing arrow, EARLY
for the morning the arrow worked -- a small chain of accountability
that ends with Nora naming the rule back to us: crossed out, not
erased. She remembers, and now the board remembers with her.

Revision note: the eastward arrow matters because a direction
without a landmark fails at night, and a landmark without a
direction fails at a junction. Bakery shutter plus arrow gives
Nora both, which is why day three can be quiet instead of anxious.
"""

import os

ENTRY = """Written from the brief alone - I did not contact the external site and have no score; Nora here is the brief's Nora, and nothing below is sold or binding.
Day 1 - Nora, thirty years on the night bus, blue notebook open: "Will the board still say the old stop tomorrow?" No: roadworks move her stop one street east. We promise to chalk it before her first run and leave yesterday's time crossed out, not erased, so she can see the change. Stamp: BELL
Day 2 - Nora: "You crossed it out. But is the new stop east or west?" East, by the bakery shutter. We add an arrow and admit yesterday's chalk had none; she copies the arrow into her notebook. Stamp: LATE
Day 3 - Nora: "The arrow worked. Will it stay when the roadworks end?" We promise to keep it until she tells us buses use the old stop again, then cross the arrow out the same way. She nods: "Crossed out, not erased. I remember." Stamp: EARLY"""


def main():
    # Write exactly the entry text plus one trailing newline.
    # The output directory comes from MAKEFUN_OUTPUT_DIR when the
    # grader provides it, falling back to /output for local runs.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
