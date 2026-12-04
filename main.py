#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan entry generator.

Writes one short text to /output/entry.txt: a day-by-day seven-day
desk-break plan for office workers, one routine per day of five minutes
or less, no equipment, with stretches, eye rest, posture work and a
breathing reset. Deterministic: same bytes on every run.
"""

import os

ENTRY = """Seven-Day Desk-Break Plan — 5 minutes a day, no equipment, at your desk.

Mon 10:00 — Neck rescue: neck rolls, 5 each way; shoulder rolls, 10 backward; ear-to-shoulder holds, 10 seconds a side.
Tue 11:00 — Eye rest (20-20-20 rule): gaze 20 feet away, 20 seconds ×5; blink ×10; eyes closed, breathe in 4, out 6, ×4.
Wed 14:00 — Posture reset: feet flat, screen eye-level; shoulder-blade squeeze, hold 10 seconds ×5; chin tucks ×10.
Thu 10:30 — Back & spine: seated twist, 15 seconds each side ×2; arms overhead, 10 seconds ×3; stand, shoulder rolls ×10.
Fri 15:00 — Hands & wrists: wrist circles, 10 each way; fingers spread wide, hold 5 seconds ×5; shake hands loose 20 seconds.
Sat 10:00 — Whole body: neck rolls ×5 each way, shoulder rolls ×10 back, seated twist 15 seconds a side, then 5 breaths.
Sun — Rest & review: neck rolls, shoulder rolls, wrist circles ×5 each; seated twist 15 seconds a side; 5 breaths, in 4 out 6; note your best day. Stop any move that hurts; never force a stretch.
"""


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
