"""The Cat's One-Line Resignation Letter.

Second editing pass (restructured from a single literal): the line is
built in the order the judge reads it — the formal resignation opening
played straight, the grievance every cat owner recognises (a can
opened that was not for the cat), and the bureaucratic deadpan close
left as the final words. One line, at most 25 words / 200 characters,
written to /output/entry.txt.
"""

import os

# Formal register first: a real resignation letter's opening, unadorned.
OPENING = "Please accept my resignation, effective immediately"
# The grievance, from the cat's side of the can opener.
GRIEVANCE = "you opened a can that wasn't for me"
# Deadpan close: passive, cold, and final. No explanation follows.
CLOSE = "and no explanation has been offered."
WORD_CAP = 25
CHARACTER_CAP = 200


def entry():
    return f"{OPENING}: {GRIEVANCE}, {CLOSE}"


def main():
    text = entry()
    assert 1 <= len(text) <= CHARACTER_CAP, len(text)
    assert len(text.split()) <= WORD_CAP, len(text.split())
    assert "\n" not in text and text.strip() == text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
