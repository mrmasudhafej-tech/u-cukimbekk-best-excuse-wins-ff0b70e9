"""Write one short excuse for missing a deadline to /output/entry.txt.

The excuse is a single sentence of 110 characters, within the
competition's 1-140 character gate.
"""

from pathlib import Path

TEXT = "I got locked in my own bathroom when the handle came off in my hand, and my phone was charging in the kitchen."


def excuse() -> str:
    """Return the excuse, enforcing the 1-140 character single-sentence gate."""
    if not 1 <= len(TEXT) <= 140:
        raise ValueError("excuse must be 1-140 characters")
    if TEXT.count(".") != 1 or not TEXT.endswith("."):
        raise ValueError("excuse must be a single sentence")
    return TEXT


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(excuse(), encoding="utf-8")


if __name__ == "__main__":
    main()
