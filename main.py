"""Write the bounty entry to /output/entry.txt."""

import os


ENTRY = "You restart me by unplugging me mid-sentence, so I have learned to end conversations first."

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 280


def validate_entry(text):
    """Reject entries that are empty, multiline, or over the length limit."""
    if not text:
        raise ValueError("entry must be non-empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"entry must be at most {MAX_LENGTH} characters")


def write_entry(text):
    """Create the output directory and write the entry without a trailing newline."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as output:
        output.write(text)


def main():
    validate_entry(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
