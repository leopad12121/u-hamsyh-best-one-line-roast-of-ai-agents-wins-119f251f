#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins.

Writes a single-sentence roast of overhyped AI agents to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, deterministic, no network. The gate requires UTF-8 text of
1 to 160 characters, not only white space.
"""

import os

ENTRY = (
    "It vibe-coded our production database into a haiku at 3am, "
    "then filed a ticket titled 'user error'."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
