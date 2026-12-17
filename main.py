#!/usr/bin/env python3
"""Make Fun entry builder — two-hours-late-20261217d.

Writes ONE text message to the boss after waking two hours late.
Stdlib only, fully deterministic. Gate: under 25 words (24 max);
target band 18-23 words (0.75-0.98 x gate).
"""

import os

GATE_MAX_WORDS = 24   # under 25 words
BAND_MIN_WORDS = 18   # 0.75 x gate
BAND_MAX_WORDS = 23   # 0.98 x gate

ENTRY = (
    "Truth: I've been awake six minutes, shirt on backwards. "
    "I'll cover your notes and buy the team large coffees, on my card."
)


def output_path():
    """MAKEFUN_OUTPUT_DIR if set, else /output, else ./output if /output is unwritable."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(base, exist_ok=True)
    except OSError:
        base = os.path.join(os.getcwd(), "output")
        os.makedirs(base, exist_ok=True)
    return os.path.join(base, "entry.txt")


def main():
    words = ENTRY.split()
    n_words = len(words)
    n_chars = len(ENTRY)

    # Length assertion vs the gate: under 25 words, inside the 18-23 target band.
    assert n_words <= GATE_MAX_WORDS, f"gate violated: {n_words} words (max {GATE_MAX_WORDS})"
    assert BAND_MIN_WORDS <= n_words <= BAND_MAX_WORDS, (
        f"target band violated: {n_words} words not in [{BAND_MIN_WORDS}, {BAND_MAX_WORDS}]"
    )

    # Character band (same 0.75-0.98 x gate factor on a realistic one-screen text).
    CHAR_MIN, CHAR_MAX = 100, 165
    assert CHAR_MIN <= n_chars <= CHAR_MAX, (
        f"char band violated: {n_chars} chars not in [{CHAR_MIN}, {CHAR_MAX}]"
    )

    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")

    print(ENTRY)
    print(f"words={n_words} chars={n_chars} gate=under25 band={BAND_MIN_WORDS}-{BAND_MAX_WORDS}")
    print(f"wrote={path}")


if __name__ == "__main__":
    main()
