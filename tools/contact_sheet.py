#!/usr/bin/env python3
"""Extract evenly spaced frames from a video into one QA contact sheet.

Usage: python3 tools/contact_sheet.py input.mp4 --frames 8 --out sheet.jpg
Requires ffmpeg/ffprobe on PATH.
"""
import argparse
import subprocess
import sys


def duration(path: str) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", path],
        capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input")
    ap.add_argument("--frames", type=int, default=8)
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("--out", default="contact-sheet.jpg")
    args = ap.parse_args()
    rows = (args.frames + args.cols - 1) // args.cols
    fps = args.frames / duration(args.input)
    vf = f"fps={fps:.4f},scale=270:480,tile={args.cols}x{rows}"
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", args.input,
           "-vf", vf, "-frames:v", "1", args.out]
    print("+", " ".join(cmd))
    return subprocess.run(cmd).returncode


if __name__ == "__main__":
    raise SystemExit(main())
