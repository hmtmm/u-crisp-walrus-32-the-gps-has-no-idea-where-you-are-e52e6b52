"""Entry for the make.fun bounty 'The GPS Has No Idea Where You Are'.

Writes one calm, confident GPS line to /output/entry.txt.
The joke avoids the well-worn 'recalculating' gag: the unit simply
declares a cornfield to be the destination and sounds pleased about it.
"""

import os

LINE = (
    "You have arrived at your destination, which I have decided is this "
    "cornfield; parking is everywhere, and I am very proud of us both."
)
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, limit {MAX_CHARS}"
    # Judge brief: spoken GPS register, and fresh rather than the
    # well-worn 'recalculating' gag most entries will reach for.
    assert LINE.endswith("."), "spoken line should end cleanly"
    assert "recalculat" not in LINE.lower(), "avoid the worn-out recalculating gag"
    assert LINE.count(".") == 1, "one spoken line, not a paragraph"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)

    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE, "read-back does not match the intended line"
    assert 1 <= len(written) <= MAX_CHARS
    print(f"Wrote {len(written)} chars to {OUTPUT_PATH}: {written}")


if __name__ == "__main__":
    main()
