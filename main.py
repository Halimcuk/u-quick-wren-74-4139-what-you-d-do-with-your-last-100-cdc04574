#!/usr/bin/env python3
"""make.fun entry: "What You'd Do With Your Last $100".

Writes exactly one line to entry.txt and nothing else.
No network, no files read outside this repo, no secrets.

The entry line answers the prompt in one breath: if this were the
entrant's last $100, they would spend it taking their parents to the
white-tablecloth restaurant the family always walked past — a small
act of payback for the childhood meal when they ordered the cheapest
thing on the menu so their parents would not have to worry.
"""
import os
from pathlib import Path

LINE = "I'd spend my last $100 taking my parents to the one restaurant with white tablecloths we always walked past, because the last time we ate out, I was the kid who ordered the cheapest thing on the menu."

# The competition expects a single short line; keep the entry inside
# a tweet-sized window so it stays one line, not a paragraph.
MIN_LENGTH = 1
MAX_LENGTH = 280


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    shared = Path("/output")
    if shared.is_dir():
        try:
            probe = shared / ".write_test"
            probe.touch()
            probe.unlink()
            return shared
        except OSError:
            pass
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    if not MIN_LENGTH <= len(LINE) <= MAX_LENGTH:
        raise SystemExit(
            f"entry line must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(LINE)}"
        )
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
