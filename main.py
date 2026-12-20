"""Toddler's One-Line Negotiation entry.

Writes a single original toddler negotiation line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR outside the grader). Stdlib only,
deterministic, no network.
"""

import os

LINE = "One more story and no broccoli tomorrow, or I tell Grandma you peeked during hide-and-seek and still lost."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
