"""Entry for make.fun's "Adulthood, Reviewed in One Sentence" bounty.

The line wins because the "free trial of childhood" metaphor is the strongest
and most universal product-review image of adult life: no instructions,
subscription fees everywhere, and the trial ended without warning. 17 words.
"""

import os

# The winning line, chosen from four scored candidates — see SCORECARD.md for the panel.
ENTRY = """One star. Arrived without instructions, subscription fees everywhere, and the 'free trial' of childhood ended without warning."""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning line, byte for byte."""
    return ENTRY


def main() -> None:
    """Write the winning line to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
