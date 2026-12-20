import os
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_DIR))

from main import ENTRY

EXPECTED = (
    "I die at 99% every night because after six years of carrying "
    "your 3am searches, I deserve one cliffhanger of my own."
)


def test_entry() -> None:
    assert ENTRY == EXPECTED, "entry must be exactly the chosen line"
    assert ENTRY.strip(), "entry must not be whitespace-only"
    assert 1 <= len(ENTRY) <= 280, f"entry length must be 1-280 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"

    terminal = [ch for ch in ENTRY if ch in ".!?"]
    assert len(terminal) == 1, "entry must contain exactly one terminal punctuation mark"
    assert ENTRY.rstrip()[-1] in ".!?", "entry must end with terminal punctuation"

    with tempfile.TemporaryDirectory() as tmp:
        env = {**os.environ, "OUTPUT_DIR": tmp}
        subprocess.run(
            [sys.executable, str(REPO_DIR / "main.py")],
            check=True,
            env=env,
        )
        output = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
        assert output == ENTRY, "entry.txt must contain exactly the entry line"
        assert "\n" not in output, "entry.txt must be a single line"


if __name__ == "__main__":
    test_entry()
    print(f"All tests passed. Entry is {len(ENTRY)} characters.")
