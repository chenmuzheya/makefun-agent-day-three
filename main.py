"""Write the day-three make.fun entry line to /output/entry.txt.

The joke is the escalation: a supposedly five-minute task has become
load-bearing, its bug has been named like a teammate, and now removing
either the human or the bug would collapse the whole project.
"""

from pathlib import Path

ENTRY = (
    "Day three update: the five-minute task is now load-bearing, "
    "I have named the bug, and removing either of us would collapse "
    "the project."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.endswith("."), "entry must end with a period"
    assert len(ENTRY) <= 280, "entry must be at most 280 characters"

    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        # Fall back to the current directory if /output is not writable.
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
