#!/usr/bin/env python3
"""StrangerSmile — a single sentence that makes a stranger smile.

Writes one warm, light-hearted sentence to /output/entry.txt for the
make.fun competition "One sentence that makes a stranger smile".

The sentence was picked for warmth first and wit second: it imagines a
small, ordinary scene at a bus stop and lets a stranger's laugh carry
the promise that the rest of the day could turn out well. It is a single
sentence of 108 characters, with no links and no wallet addresses, so it
meets the competition's entry gate (UTF-8 text, 1-280 characters).
"""

import os

SENTENCE = (
    "I don't know your name, but your laugh just convinced this whole "
    "bus stop that today might turn out alright."
)

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")
    print(f"Wrote {len(SENTENCE)} characters to {path}")


if __name__ == "__main__":
    main()
