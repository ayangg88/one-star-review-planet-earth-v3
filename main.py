"""One-star review of Planet Earth.

A single one-liner for the make.fun bounty
"One Star Reviews of Planet Earth": a traveller's complaint about
the planet, written as a hotel review. Deterministic, standard
library only: it writes the review to /output/entry.txt and prints
it, so the exact same bytes come out on every run.
"""

import os

ENTRY = (
    "One star. The brochure promised a blue planet; it never said "
    "the blue part tries to drown you, the green part tries to eat "
    "you, and the host is missing."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> str:
    """Write the review to the output file and print it."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    return ENTRY


if __name__ == "__main__":
    main()
