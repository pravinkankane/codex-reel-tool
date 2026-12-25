#!/usr/bin/env python3
"""Pre-publish QA probe for a vertical Reel MP4.

Usage: python3 tools/qa_checklist.py reel.mp4
Checks dimensions, fps, duration and audio via ffprobe, then prints the
manual checklist that a probe cannot verify.
"""
import json
import subprocess
import sys

MANUAL = [
    "Hook understandable muted in first 2 seconds",
    "Each spoken beat has distinct, matching footage (no generic filler)",
    "Every on-screen word spell-checked; idiom direction correct",
    "End follow/subscribe callout spoken and on-screen",
    "Claims fact-checked; honest catch included; no unverified prices",
    "Assets original/licensed; AI visuals disclosed + native AI label planned",
    "Caption, hashtags and destination account verified; not already posted",
]


def probe(path: str) -> dict:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_streams", "-show_format",
         "-of", "json", path],
        capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    data = probe(sys.argv[1])
    video = next((s for s in data["streams"] if s["codec_type"] == "video"), None)
    audio = next((s for s in data["streams"] if s["codec_type"] == "audio"), None)
    dur = float(data["format"].get("duration", 0))
    checks = []
    if video:
        checks.append(("1080x1920", (video["width"], video["height"]) == (1080, 1920),
                       f'{video["width"]}x{video["height"]}'))
        num, den = video["avg_frame_rate"].split("/")
        fps = float(num) / float(den) if float(den) else 0
        checks.append(("30fps", abs(fps - 30) < 0.5, f"{fps:.2f}fps"))
    else:
        checks.append(("video stream", False, "missing"))
    checks.append(("audio stream", audio is not None, "present" if audio else "missing"))
    checks.append(("duration 15-60s", 15 <= dur <= 60, f"{dur:.1f}s"))
    failed = 0
    for name, ok, detail in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")
        failed += 0 if ok else 1
    print("\nManual checks:")
    for item in MANUAL:
        print(f"  [ ] {item}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
