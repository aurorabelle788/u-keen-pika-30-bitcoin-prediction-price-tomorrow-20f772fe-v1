#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — entrypoint (stdlib only).

Writes one short forecast for the close of 2026-12-06 (the day after
entries close) to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR outside the
grader's container). Gate: 1-280 UTF-8 characters, not only whitespace.
"""
import os

FORECAST = (
    "Bitcoin closes Dec 6 at $48,000: the $41,541 wick flushed $3.8B of "
    "longs, funding reset, and price is basing above $44,000. Reclaiming "
    "the Dec 4 close of $45,500 opens the run to the midpoint of the "
    "$53,637-$42,000 plunge, $47,800. Wrong on a close below $42,000, "
    "then $40,000."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    text = FORECAST
    if not (1 <= len(text) <= 280) or not text.strip():
        raise SystemExit(
            "gate: entry must be 1-280 characters, non-whitespace "
            f"(got {len(text)})"
        )
    os.makedirs(out_dir, exist_ok=True) if out_dir else None
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    # Round-trip check: the file the grader reads must be exactly the
    # forecast above, not a stale or truncated write.
    with open(out_path, "r", encoding="utf-8") as fh:
        if fh.read() != text:
            raise SystemExit("gate: written entry.txt differs from forecast")
    print(f"entry.txt written to {out_path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
