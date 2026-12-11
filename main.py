#!/usr/bin/env python3
"""Print a one-line joke about robots taking over everyday life.

Standard library only, no network, identical output on every run.
"""

LINE = (
    "The robots moved in quietly: at 6 a.m. the vacuum patrols 4 rooms, "
    "the fridge orders 2 litres of milk, the doorbell screens guests—"
    "and I still pay 100% of the rent."
)


import os
from pathlib import Path


def output_directory() -> Path:
    """Return the grader output directory, with a local fallback."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    mounted = Path("/output")
    if mounted.is_dir():
        return mounted
    return Path.cwd() / "output"


def main() -> int:
    # One line only: setup (three robots, three chores, exact numbers),
    # then the punchline lands on the rent.
    assert "\n" not in LINE, "joke must be one line"
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
