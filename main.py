"""One English sentence, at most 20 words: excuse for missing a meeting.

Construction: the excuse flatters the speaker's own diligence -- the
meeting was rehearsed so thoroughly in his head that memory filed it as
attended. It is short, natural to say out loud to a boss, and the
self-own lands without blaming traffic, tech, or anyone else.
"""

import os

ENTRY = (
    "Sorry — I rehearsed that meeting in my head so thoroughly that I "
    "honestly thought I'd already attended it."
)
LIMIT = 150  # gate cap; the brief also caps the sentence at 20 words
WORD_LIMIT = 20


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    assert len(ENTRY.split()) <= WORD_LIMIT, f"entry is {len(ENTRY.split())} words"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    elif os.path.isdir("/output") and os.access("/output", os.W_OK):
        out_dir = "/output"
    else:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars, {len(ENTRY.split())} words to {path}")


if __name__ == "__main__":
    main()
