"""The End Is Nigh: Funniest Doomsday Prediction entry.

Writes one doomsday prediction line to /output/entry.txt.
Pure Python 3.13 standard library, no network.
"""

import os

DOOMSDAY = (
    "Friday, 14 June 2030: the world ends because someone forgot "
    "to renew Earth's domain name, and the universe just let it expire."
)
# Recipe (lessons #63/#64): max 2 clauses — 1 setup + 1 punch, punch last;
# specific date (Friday verified via `date -d 2030-06-14`) + one idea:
# Earth's domain renewal lapses on that day. No obvious angle
# (asteroid/nuke/AI/zombie/climate/2012/Y2K).


def main() -> None:
    # Gate guard: the sealed scorer requires 1-200 UTF-8 characters.
    assert 1 <= len(DOOMSDAY) <= 200, "doomsday line out of gate range"
    assert "\n" not in DOOMSDAY, "doomsday line must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(DOOMSDAY + "\n")


if __name__ == "__main__":
    main()
