"""One-Star Review, Written by the Cat.

Writes a single one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to $MAKEFUN_OUTPUT_DIR/entry.txt.

Gate (RULES.txt): the file must be UTF-8 text of 1 to 130 characters,
not only white space. The review is kept to roughly 20 words.
"""

import os

ENTRY = (
    "One star. He stole my sunny chair, typed over my tail on every call, "
    "and calls this a home office. I call it a hostage situation."
)


def main() -> None:
    text = ENTRY
    # Gate checks from RULES.txt.
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= 130, f"entry is {len(text)} chars, gate is 1-130"
    words = text.split()
    assert 15 <= len(words) <= 30, f"entry is {len(words)} words, want ~20"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
