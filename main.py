#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — entry generator.

Writes the single judged price call to ``entry.txt`` under
``$MAKEFUN_OUTPUT_DIR`` (fallback ``./output``).

The call is fully deterministic: no network, no randomness, no clock.
Every run produces byte-identical output.
"""

import os
import sys

ENTRY = (
    "Ethereum slides to $1,350 tomorrow as the $1,518 rejection extends "
    "the week's 15% slide; dead if ETH closes a 4h candle above $1,467."
)

# Anchors the call must keep consistent (judge criterion 5): one target,
# one catalyst level, one invalidation level. If any anchor drifts out of
# ENTRY the entry is silently a different call, so fail loudly instead.
TARGET_PRICE = "$1,350"
CATALYST_LEVEL = "$1,518"
INVALIDATION_LEVEL = "$1,467"

MAX_CHARS = 240


def count_sentences(text):
    """Count sentences by terminal punctuation (. ! ?).

    The call joins its two clauses with a semicolon, so it counts as one
    sentence here; the gate allows 1-2, so that is fine.
    """
    return sum(1 for ch in text if ch in ".!?")


def validate(text):
    """Check the entry against the competition gates; raise on failure."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 240-char limit" % len(text))
    n = count_sentences(text)
    if not 1 <= n <= 2:
        raise ValueError("entry must be 1-2 sentences, got %d" % n)
    for label, anchor in (
        ("target", TARGET_PRICE),
        ("catalyst", CATALYST_LEVEL),
        ("invalidation", INVALIDATION_LEVEL),
    ):
        if text.count(anchor) != 1:
            raise ValueError(
                "entry must mention its %s level %s exactly once" % (label, anchor)
            )
    text.encode("utf-8")  # must be valid UTF-8


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    if "--print" in argv:
        validate(ENTRY)
        print(ENTRY)
        return 0
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    if os.path.exists(out_dir) and not os.path.isdir(out_dir):
        print("ERROR: output dir %s exists and is not a directory" % out_dir,
              file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("ERROR: entry.txt drifted from ENTRY", file=sys.stderr)
        return 1
    print("wrote %s (%d chars)" % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
