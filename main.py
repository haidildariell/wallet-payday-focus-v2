"""Your Wallet the Day After Payday: One Honest Line.

The wallet speaks for itself, one day after payday: rich yesterday,
six dollars and a gas-station sushi receipt today.
"""

import os

# The joke is built from three named beats: yesterday's wealth, today's
# remains, and the closing whisper that caused the collapse.
BEAT_YESTERDAY = "Yesterday I was fat with $1,840"
BEAT_TODAY = "today I'm just $6, a gas-station sushi receipt"
BEAT_CLOSING = "and the echo of you whispering, 'We deserve this.'"

MAX_LENGTH = 200


def build_entry():
    """Assemble the one honest line from its beats."""
    return f"{BEAT_YESTERDAY}; {BEAT_TODAY}, {BEAT_CLOSING}"


def validate_entry(text):
    """Enforce the bounty gate: one line, 1-200 characters."""
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError(f"entry length {len(text)} outside 1-{MAX_LENGTH}")
    return text


ENTRY = validate_entry(build_entry())


def write_entry(text):
    """Write the entry to /output/entry.txt, falling back to output/entry.txt."""
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text + "\n")
            return path
        except OSError:
            continue
    return None


def main():
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
