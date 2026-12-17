"""One-line entry: a cat's out-of-office auto-reply."""

from pathlib import Path

MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")
LINE = (
    "Out of office: my human is on vacation, so your urgent email will be "
    "sat on, knocked off the counter, and answered after my nap with "
    "unblinking eye contact."
)


def check(text: str) -> str:
    """Return the entry only if it fits the one-line gate."""
    assert text == text.strip(), "entry must not have surrounding space"
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry exceeds {MAX_CHARS} characters"
    return text


def main() -> None:
    entry = check(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
