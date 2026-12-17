"""A mock-official ruling that ends a heated group chat."""
import os
from pathlib import Path

TEXT = (
    "Ruling from the couch court: both sides win, debate adjourned, "
    "snacks are the only agenda item now."
)
WORD_LIMIT = 25  # one reply, then the thread goes quiet


def write_entry() -> str:
    assert len(TEXT.split()) <= WORD_LIMIT
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    return TEXT


if __name__ == "__main__":
    print(write_entry())
