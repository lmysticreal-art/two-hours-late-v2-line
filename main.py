"""Write one late-for-work excuse text to the entry file.

The message is a single fixed line: the excuse sent to the boss
after waking up two hours late.
"""

import os
from pathlib import Path

EXCUSE = (
    "Boss, my bed hid my phone at 7:00, then played dead until 9:00. "
    "I searched the sheets like a crime scene. I was the body."
)


def entry_path() -> Path:
    """Return where the grader expects the entry text."""
    graded = Path("/output/entry.txt")
    if graded.parent.is_dir():
        return graded
    local = Path(__file__).resolve().parent / "output" / "entry.txt"
    local.parent.mkdir(parents=True, exist_ok=True)
    return local


def main() -> None:
    assert 1 <= len(EXCUSE) <= 180, "entry must fit the 180-char gate"
    assert len(EXCUSE.split()) <= 25, "excuse must stay within 25 words"
    path = entry_path()
    # Exact bytes, no trailing newline, readable mode for the grader.
    path.write_bytes(EXCUSE.encode("utf-8"))
    os.chmod(path, 0o644)
    print(EXCUSE)


if __name__ == "__main__":
    main()
