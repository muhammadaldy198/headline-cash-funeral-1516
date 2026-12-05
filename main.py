#!/usr/bin/env python3
"""Write a single newspaper headline to /output/entry.txt."""

from pathlib import Path


# The procession waits while payment is settled the old-fashioned way.
HEADLINE = "Crypto's Funeral Stalls: Pallbearers Won't Lift Coffin Without Physical Cash"


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(HEADLINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
