"""ETH Tomorrow: Sharpest Price Call Wins — make.fun entry generator.

Writes a single deterministic entry text to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback ./output/entry.txt). No network, no randomness, no dependencies.
"""

import os
import sys

ENTRY = "Ethereum slides to $1,350 tomorrow as the $1,518 rejection extends the week's 15% slide; dead if ETH closes a 4h candle above $1,467."


def main() -> int:
    # Gate validation (competition.yaml): UTF-8, 1-240 chars, 1-2 sentences,
    # not whitespace-only.
    if not ENTRY or not ENTRY.strip():
        print("error: entry is empty or whitespace-only", file=sys.stderr)
        return 1
    try:
        encoded = ENTRY.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"error: entry is not UTF-8: {exc}", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 240:
        print(f"error: entry length {len(ENTRY)} out of 1-240 range", file=sys.stderr)
        return 1
    sentences = [s for s in ENTRY.split(".") if s.strip()]
    # ENTRY ends with a period, so split produces a trailing empty part.
    if not 1 <= len(sentences) <= 2:
        print(f"error: entry has {len(sentences)} sentences, expected 1-2", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "wb") as f:
        f.write(encoded)

    # Read back and verify byte-identical, no trailing newline added.
    with open(out_path, "rb") as f:
        actual = f.read()
    if actual != encoded:
        print("error: entry.txt drifted from ENTRY (not byte-identical)", file=sys.stderr)
        return 1

    print(f"wrote {out_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
