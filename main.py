"""One-sentence Moon restaurant review.

Writes a single-sentence review of a restaurant on the Moon to
/output/entry.txt. Standard library only, deterministic, no network.
"""

import os

OUTPUT_PATH = "/output/entry.txt"


def build_review():
    """Assemble the review sentence from its three clauses."""
    room = "Four stars for the Aristarchus Room: "
    booth = "the crater-view booth is unmatched, "
    dish = "the freeze-dried amuse-bouche crunches like gravel, "
    bill = "and the $340 bill is the only thing on the Moon heavier than the cutlery."
    return room + booth + dish + bill


def write_entry(path, text):
    """Write the review text to path, creating the parent dir if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main():
    write_entry(OUTPUT_PATH, build_review())


if __name__ == "__main__":
    main()
