#!/usr/bin/env python3
"""Split a script into phrase captions with proportional timings.

Usage:
    python3 tools/caption_timing.py --script script.txt --duration 30
    echo "Hook line. Second beat here." | python3 tools/caption_timing.py --duration 15

Phrases are split on sentence/clause punctuation, then timed in proportion
to word count. Output: TSV of start, end, phrase.
"""
import argparse
import re
import sys


def split_phrases(text: str) -> list[str]:
    parts = re.split(r"(?<=[.!?;:])\s+|\n+", text.strip())
    return [p.strip() for p in parts if p.strip()]


def time_phrases(phrases: list[str], duration: float) -> list[tuple[float, float, str]]:
    weights = [max(1, len(p.split())) for p in phrases]
    total = sum(weights)
    out, t = [], 0.0
    for phrase, w in zip(phrases, weights):
        span = duration * w / total
        out.append((round(t, 2), round(t + span, 2), phrase))
        t += span
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--script", help="path to script text file (default: stdin)")
    ap.add_argument("--duration", type=float, required=True, help="total seconds")
    args = ap.parse_args()
    text = open(args.script, encoding="utf-8").read() if args.script else sys.stdin.read()
    phrases = split_phrases(text)
    if not phrases:
        print("no phrases found", file=sys.stderr)
        return 1
    for start, end, phrase in time_phrases(phrases, args.duration):
        print(f"{start:.2f}\t{end:.2f}\t{phrase}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
