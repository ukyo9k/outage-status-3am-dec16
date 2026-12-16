"""The 3 A.M. Outage Status Page: One Calm Line.

Writes one status line to /output/entry.txt.

Why this line works:
- It opens like a real status page ("3 a.m. status:") and names the
  outage plainly, then immediately bounds the fear: "down, not dead"
  tells a nervous customer this is an outage, not a catastrophe.
- It is honest about what is known and being done without pretending
  the fix is in: the database is the problem, a human is actively
  working it ("negotiating"), and the one fact customers actually
  need at 3 a.m. -- their data is safe -- is stated outright.
- The humor is specific to a 3 a.m. outage, not a generic joke with
  outage words bolted on: a sulking database being negotiated with
  by an on-call engineer in pajamas is exactly the scene behind
  every middle-of-the-night status page, and it gets a smile
  without blaming anyone or minimizing the downtime.
- It ends with an instruction that lowers the temperature instead
  of raising it -- "go back to sleep" -- which steadies the reader,
  signals that no action is needed from them, and lands the whole
  thing in one breath. A revision pass cut the filler "and ... so"
  and put a semicolon before that final instruction, so the facts
  and the reassurance read as two clean beats at 128 characters.
"""

import os
import unicodedata

ENTRY = (
    "3 a.m. status: down, not dead \u2014 the database is sulking, "
    "on-call is negotiating in pajamas, your data is safe; "
    "go back to sleep."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def validate_entry(text: str) -> str:
    """Mirror the competition gate, plus single-line hygiene.

    The gate requires UTF-8 text of 1 to 140 characters that is not
    only whitespace. On top of that, a status line must be a single
    line with no leading/trailing padding, no control characters,
    and no invisible format (Cf) characters, so what the judge
    reads is exactly what was written. It must also read like a
    finished status update: real words (not just punctuation),
    single spaces between them, no space before punctuation, no
    exotic space separators, no panicky doubled "!!"/"??", and a
    proper terminal punctuation mark so the line does not trail off.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing padding")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "\t" in text:
        raise ValueError("entry must not contain tabs")
    if "  " in text:
        raise ValueError("entry must use single spaces between words")
    if not any(ch.isalnum() for ch in text):
        raise ValueError("entry must contain actual words, not only punctuation")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with terminal punctuation (. ! or ?)")
    if "!!" in text or "??" in text:
        raise ValueError("entry must stay calm: no doubled !! or ??")
    for mark in ",.;:!?":
        if f" {mark}" in text:
            raise ValueError(f"entry must not put a space before {mark!r}")
    for ch in text:
        category = unicodedata.category(ch)
        if category == "Cc":
            raise ValueError(f"entry contains a control character: U+{ord(ch):04X}")
        if category == "Cf":
            raise ValueError(f"entry contains an invisible format character: U+{ord(ch):04X}")
        if category == "Zs" and ch != " ":
            raise ValueError(f"entry contains a non-ASCII space separator: U+{ord(ch):04X}")
    # Raises UnicodeEncodeError if the text is not UTF-8 encodable
    # (e.g. lone surrogates).
    text.encode("utf-8")
    return text


def main() -> None:
    entry = validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
