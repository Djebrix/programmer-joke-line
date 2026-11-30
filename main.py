#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Writes one line of programmer comedy to $ENTRY_OUTPUT_DIR/entry.txt
(default /output). Stdlib only, no network, deterministic: the same
line every run, 71 characters, inside the 1-140 gate.
"""

import os

JOKE = "I pushed to main on a Friday. The rollback worked. The weekend did not."


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(JOKE) <= 140, f"joke length {len(JOKE)} out of range"
    assert JOKE.strip(), "joke must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
