"""Write the last words of a phone battery at one percent."""

import os
from pathlib import Path

MAX_CHARS = 160
MAX_WORDS = 25
ENTRY = "I warned you at 20%, begged at 10%, and now at 1% you act surprised — tell my charger I loved her."


def output_path():
    configured = os.environ.get("MAKEFUN_OUTPUT")
    if configured:
        return Path(configured)
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def validate(text):
    assert text.strip() == text, "entry must not have surrounding whitespace"
    assert not any(ord(char) < 32 or ord(char) == 127 for char in text), (
        "entry must contain no control characters, including line breaks"
    )
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-160 characters"
    assert 1 <= len(text.split()) <= MAX_WORDS, "entry must be at most 25 words"
    assert text.endswith((".", "!", "?")), "entry must end as a complete line"


def main():
    validate(ENTRY)
    payload = ENTRY.encode("utf-8")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(payload)
    written = path.read_bytes()
    assert written == payload, "read-back mismatch"
    assert written.decode("utf-8") == ENTRY, "read-back text mismatch"


if __name__ == "__main__":
    main()
