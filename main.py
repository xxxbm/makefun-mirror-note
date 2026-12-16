"""Bathroom-mirror note entry: one line, stuck up for the morning.

The note is assembled from the apology, the evidence, and the
promise, so the single-line and length checks guard the joke
itself rather than a copy of it.
"""
from pathlib import Path

APOLOGY = "Sorry about the toothpaste on your towel."
EVIDENCE = "In my defence, it was 6 a.m. and the towel started it."
PROMISE = "Coffee's on, yours is the blue mug, extra foam. Love you."

LINE = f"{APOLOGY} {EVIDENCE} {PROMISE}"
LIMIT = 160


def validate_note(text: str) -> str:
    if "\n" in text.strip():
        raise ValueError("a sticky note holds one line, not a letter")
    if len(text) > LIMIT:
        raise ValueError(f"note is {len(text)} chars, limit {LIMIT}")
    if "Coffee" not in text or "Sorry" not in text:
        raise ValueError("the note lost its apology or its coffee")
    return text


def deliver(text: str) -> Path:
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("no writable output folder for the mirror note")


if __name__ == "__main__":
    checked = validate_note(LINE)
    print(deliver(checked))
    print(checked)
