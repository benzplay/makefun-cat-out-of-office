"""Cat's Out-of-Office entry for make.fun."""

from pathlib import Path

ENTRY = (
    "Auto-reply: She is on vacation, I have promoted myself to management, "
    "and your email is being pushed slowly off the counter for review. "
    "Eye contact will be maintained."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be one line")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
