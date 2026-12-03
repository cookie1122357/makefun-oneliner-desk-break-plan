"""Seven-Day Desk-Break Plan — one routine a day, five minutes or less, no equipment."""

import os

ENTRY = """Seven-Day Desk-Break Plan (5 min/day, no equipment)
Mon \u2014 Neck: slow half-circles, 5 each way; chin tucks x10.
Tue \u2014 Eyes: look 6m away for 20s, blink hard x10, repeat 3x.
Wed \u2014 Shoulders: roll back x10, squeeze shoulder blades 5s x5.
Thu \u2014 Spine: seated twist each side 30s; stand, reach up, fold down.
Fri \u2014 Wrists: circles x10 each way; prayer stretch 20s.
Sat \u2014 Hips: seated march 30s; standing quad stretch 20s each leg.
Sun \u2014 Breathe: in 4s, hold 4s, out 6s x5; shake out your arms and unclench your jaw.
Rule: stand up every hour, even if it is just to get water."""
LIMIT = 1000


def run():
    text = ENTRY.strip()
    assert text and len(text) <= LIMIT, "entry must be 1-%d chars, got %d" % (LIMIT, len(text))
    for day in ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"):
        assert day in text, "entry must cover all seven days, missing %s" % day
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    run()
