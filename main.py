#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan entry generator.

Writes one short text to /output/entry.txt: a day-by-day seven-day
desk-break plan for office workers, one routine per day of five minutes
or less, no equipment, with stretches, eye rest, posture work and a
breathing reset. Deterministic: same bytes on every run.
"""

import os

ENTRY = """Seven-Day Desk-Break Plan — 5 minutes a day, no equipment, at your desk.

Mon 10:00 — Neck & shoulders: slow neck rolls, 5 each way; shoulder rolls, 10 backward; ear-to-shoulder hold, 10 seconds each side.
Tue 11:00 — Eye rest: look 20 feet away for 20 seconds, 5 times; blink slowly 10 times; eyes closed: breathe in 4, out 6, ×4.
Wed 14:00 — Posture reset: sit tall, squeeze shoulder blades, hold 10 seconds ×5; chin tucks, 10 slow reps.
Thu 10:30 — Back & spine: seated twist each side 15 seconds ×2; arms overhead, hold 10 seconds ×3.
Fri 15:00 — Hands & wrists: wrist circles, 10 each way; fingers spread wide, hold 5 seconds ×5; shake hands loose for 20 seconds.
Sat 10:00 — Whole body: neck rolls 5 each way, shoulder rolls 10 backward, seated twist each side 15 seconds, then 5 slow breaths.
Sun — Rest & review: neck rolls, shoulder rolls and wrist circles, 5 each, then note your best day for next week. Stop any move that hurts; keep everything gentle.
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
