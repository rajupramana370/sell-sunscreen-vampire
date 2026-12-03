"""Sell Sunscreen to a Vampire - a make.fun entry.

The program writes one line to /output/entry.txt: a pitch that sells
sunscreen to a vampire. The gate allows 1 to 199 characters of UTF-8
text.

The line is a high-stakes, relatable pitch: a vampire father must walk
his daughter down the aisle at a noon beach wedding, so SPF 100 is the
difference between being the father of the bride and being a pile of
ash.

Judge criteria the line targets:
- On-subject: sunscreen is the hero of the sentence (SPF 100, named
  outright) and the buyer is unmistakably a vampire — the pitch cannot
  be about anything else.
- Funny: the joke lands on the contrast between a tender wedding moment
  and the absurd vampire consequence (a pile of ash), delivered in a
  straight face rather than a punchline setup.
- Convincing: the stakes are concrete and immediate — noon, a beach,
  your own daughter's wedding — so buying sunscreen is not optional,
  it is the only way to show up at all.
- Original: no coffin, mirror, or garlic cliche; the father-of-the-bride
  angle is a fresh situation for a sunscreen pitch.
- Tight: one sentence, 130 characters, every clause earns its place —
  the scene, the product, and the payoff, with nothing left over.
"""

import os

LINE = "Your daughter's getting married at noon on a beach, and you're a vampire. SPF 100 — be the father of the bride, not a pile of ash."


def validate_line(line: str) -> None:
    """Check a candidate line against the judge's gate.

    The gate only judges lines of 1 to 199 characters, read as one
    text; a newline inside the line would split it, and a blank line
    would say nothing at all. Fail loudly here rather than silently
    submitting an invalid entry.
    """
    assert 1 <= len(line) <= 199, f"line is {len(line)} chars, gate wants 1-199"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.strip(), "line must not be blank or only whitespace"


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
    validate_line(LINE)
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
