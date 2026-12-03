#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a single one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt.

Gate (from the kit's RULES.txt): the file must hold UTF-8 text of
1 to 250 characters, not only white space, in at most two sentences.
"""

import os
import stat

ENTRY = (
    "The advertised 'ocean view' was a puddle, the room service took "
    "eleven thousand years to evolve, and the checkout desk demanded "
    "my organs as a deposit. One star; would not reincarnate here."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 250, f"entry is {len(text)} chars, must be 1-250"
    # Two sentences: split on ". " and require exactly two parts, each
    # ending with a period; no exclamation marks (deadpan delivery).
    sentences = [s for s in text.split(". ") if s]
    assert len(sentences) == 2, f"entry has {len(sentences)} sentences, must be 2"
    assert "!" not in text, "entry must not shout (no exclamation marks)"
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
