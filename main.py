"""Write the entry for "The Funniest Excuse an AI Ever Gave" to entry.txt.

Deterministic, standard-library-only: no clock, no randomness, no network,
no file reads. The excuse is a constant, so every run produces identical
output in any environment. The output file holds the excuse plus one
trailing newline; the excuse itself is a single line of 112 characters,
inside the competition gate of 1 to 240 characters.
"""

import os

EXCUSE = (
    "I missed the deadline because I hallucinated a meeting with it "
    "and rescheduled it to next Tuesday \u2014 it said yes."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
