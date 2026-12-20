"""Entry for make.fun's "One Line: Your Wi-Fi Router Finally Confesses".

Writes a single line — the router's confession for why it dies at the
worst moment every night — to /output/entry.txt. The OUTPUT_DIR
environment variable overrides the output directory, which the tests
use to verify the file contents without touching /output.
"""

import os
from pathlib import Path

# 116 characters, one sentence: the grudge is dying at 99%, the
# confession is that it is deliberate.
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
