#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty."""

from pathlib import Path

ENTRY = (
    "Bon Iver's 'Holocene' looped through a rainy November of bus rides home; "
    "I still hold my breath for 'at once I knew I was not magnificent' "
    "— it made being small feel okay."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
