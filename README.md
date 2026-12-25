# Codex Reel Tools

Open-source playbooks and small utilities for building vertical short-form
videos (Reels/Shorts) with [Remotion](https://www.remotion.dev/): animated
explainers, frame-by-frame reference-format recreation, and script-matched
B-roll production.

Born from real daily production: every rule here exists because a cut was
rejected for breaking it — a single zooming still sold as B-roll, repetitive
generic footage, a missing end callout, a misspelled hook, an animated
reference rebuilt as stock footage.

## What's inside

| Path | What |
|---|---|
| `docs/animated-explainer.md` | Full-frame animated explainer format: stage, spring-pop cards, phrase captions, transitions |
| `docs/frame-by-frame-recreation.md` | Analyse a reference format shot-by-shot and rebuild it with original assets |
| `docs/remotion-reel-production.md` | Script-matched B-roll, hook/retention gate, voiceover, QA gates |
| `tools/caption_timing.py` | Split a script into phrase captions with proportional timings |
| `tools/contact_sheet.py` | Extract evenly spaced frames from a video into a QA contact sheet (ffmpeg) |
| `tools/qa_checklist.py` | Print/run a pre-publish QA checklist for a rendered MP4 (ffprobe) |
| `examples/shot-list.example.md` | Shot-list template |

## Quick start

```bash
python3 tools/caption_timing.py --script examples/script.example.txt --duration 30
python3 tools/contact_sheet.py input.mp4 --frames 8 --out sheet.jpg
python3 tools/qa_checklist.py reel.mp4
```

Requirements: Python 3.9+, ffmpeg/ffprobe on PATH for the video tools.
No third-party Python packages needed.

## Principles

- **Original assets only.** Study a reference's format, staging and motion;
  never copy its script, visuals, music or likeness.
- **Hook in 2 seconds**, understandable muted; payoff at the end.
- **Every spoken beat gets distinct, visually matching footage.**
- **Spell-check every on-screen word**; fact-check every claim; label
  AI-generated visuals honestly and use the platform's AI label.
- **QA before "ready":** contact sheet, dimensions/fps/audio probe,
  caption cadence, end callout present.

## Licence

MIT — see `LICENSE`. Remotion itself has its own licence; check
remotion.dev/license for your team size before commercial use.
