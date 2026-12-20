import os
from pathlib import Path

ENTRY = (
    "I die at 99% every night because after six years of carrying "
    "your 3am searches, I deserve one cliffhanger of my own."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
