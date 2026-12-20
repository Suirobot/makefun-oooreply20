"""Funniest one-line out-of-office auto-reply.

The joke: every work alert is muted, except the one vehicle
that still deserves an immediate response.
"""

from pathlib import Path

ENTRY = (
    "Thanks for your email. I'm out until Monday, my laptop is in a "
    "drawer, and the only alerts I'm accepting are from the ice-cream truck."
)
MAX_CHARS = 200


def validate(text: str) -> str:
    """Check the entry obeys the one-line contract."""
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit {MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    return text


def emit(text: str) -> None:
    """Write the entry to the output file and stdout."""
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


def main() -> None:
    emit(validate(ENTRY))


if __name__ == "__main__":
    main()
