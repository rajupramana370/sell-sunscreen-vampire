"""Sell Sunscreen to a Vampire - a make.fun entry.

The program writes one line to /output/entry.txt: a pitch that sells
sunscreen to a vampire. The gate allows 1 to 199 characters of UTF-8
text.

The line is a high-stakes, relatable pitch: a vampire father must walk
his daughter down the aisle at a noon beach wedding, so SPF 100 is the
difference between being the father of the bride and being a pile of
ash. It is unmistakably on subject (sunscreen + vampire), fresh (no
coffin, mirror, or garlic cliche), and tight enough to land in one read.
"""

import os

LINE = "Your daughter's getting married at noon on a beach, and you're a vampire. SPF 100 — be the father of the bride, not a pile of ash."


def write_entry() -> str:
    """Write LINE to entry.txt and return the path used."""
    for base in ("/output", "output"):
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE)
            return path
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


def main() -> None:
    # The gate only judges lines of 1 to 199 characters; fail loudly
    # here rather than silently submitting an invalid entry.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, gate wants 1-199"
    # The gate reads one text: a newline inside the line would split it,
    # so refuse one here rather than submitting a broken entry.
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    path = write_entry()
    # Read the file back and verify the gate sees exactly what we wrote:
    # one line, UTF-8, non-blank, within the 199-character limit, and the
    # same number of bytes as the line encodes to.
    with open(path, "r", encoding="utf-8") as fh:
        saved = fh.read()
    assert saved == LINE, "entry.txt content differs from LINE"
    assert saved.strip(), "entry.txt must not be only whitespace"
    assert len(saved.encode("utf-8")) == len(LINE.encode("utf-8")), "byte length mismatch"
    print(f"wrote {len(LINE)} chars to {path} (verified read-back)")
    print(LINE)


if __name__ == "__main__":
    main()
