"""Funniest Forecast for a City That Isn't.

Writes one line: a weather forecast for Drizzlewick, a city that does
not exist. Pure stdlib, no network, deterministic.
"""

import os

LINE = (
    "Drizzlewick: rain, frogs by evening, a high of 11, "
    "a low of 9, and a 100% chance you'll wish you'd stayed in bed."
)


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 120, f"line is {len(line)} chars, must be 1-120"
    assert "\n" not in line, "entry must be a single line"
    assert line.endswith("."), "entry must end with a full stop"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
