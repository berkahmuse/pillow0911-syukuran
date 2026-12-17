"""The pillow's midnight text: spoiler, you win, now sleep.

Rehearsing tomorrow's argument into the pillow is the midnight ritual.
"""

import pathlib

LINES = [
    "Stop rehearsing tomorrow's argument into me at midnight; spoiler: you win, now sleep.",
]


def entry_text() -> str:
    return "\n".join(LINES)


def validate(text: str) -> str:
    """Gate checks: one line, at most 140 characters, closing period."""
    assert "\n" not in text, "entry must be a single line"
    assert text.strip() == text, "no leading or trailing whitespace"
    assert 1 <= len(text) + 1 <= 140, "outside gate 1-140"
    assert text.endswith("."), "line must end with a period"
    assert "midnight" in text, "the text arrives at midnight"
    return text


def main() -> None:
    text = entry_text()
    assert 1 <= len(text) + 1 <= 140, "outside gate 1-140"
    assert text.endswith("."), "line must end with a period"
    target = pathlib.Path("/output") / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes((text + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
