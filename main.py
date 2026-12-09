"""Write one short excuse for missing a deadline to /output/entry.txt."""

from pathlib import Path

TEXT = "I got locked in my own bathroom when the handle came off in my hand, and my phone was charging in the kitchen."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
