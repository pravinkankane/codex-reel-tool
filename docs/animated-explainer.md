# Animated Explainer Reel

Use when a reference is an animated explainer and the new video must match
that style. A B-roll version is **not** similar — do not substitute stock
footage for animation.

## Stack

- Remotion project; install matching package versions with `npx remotion add`
  so `@remotion/transitions`, `shapes`, `paths`, `motion-blur`, `captions`,
  `google-fonts`, `noise`, `layout-utils` match core exactly.
- Remotion spring/interpolate + `TransitionSeries` covers explainer motion;
  extra animation runtimes are usually unnecessary licence/runtime risk.

## Reference analysis first

- Note transcript, on-screen text sequence, pacing (duration, beats), CTA.
- State what cannot be seen (exact colours, character details) instead of
  inventing it.
- Compare against any previous version frame by frame: layout fill, text
  size, captions, transitions, empty space. List differences before rebuilding.

## Style rules

- Full-frame stage: content centred, fills width, no empty bottom half.
  Background colour change per scene = pattern interrupt.
- Bold headline ~90–110px at 1080 wide, one accent colour per scene.
- One idea per scene, 3–5s, spring pop-in (damping ~11), slight rotation
  settle, hard-shadow cards (border + offset shadow), animated counters/bars.
- UI mockups must be original: browser bar, menu rows, buttons — never copy
  another creator's assets, script or music.
- Phrase captions: pill in the bottom safe area (~150px from bottom at
  1920 tall), changes with speech, pop scale.
- Transitions: slide/wipe ~12 frames between scenes; progress bar on top.
- Sound: voice first, pop SFX on scene changes, soft bed ducked low,
  generated/licensed audio only.
- Hook frame 1 understandable muted; payoff + follow/subscribe CTA spoken
  and on-screen; spell-check every word; include the honest catch;
  omit unverified claims.

## QA

- Contact sheet of 8 frames; check overflow/crop (cards in flex rows need
  explicit narrow widths).
- Probe: 1080×1920, 30fps, audio present.
- If pronunciation cannot be transcription-verified, say so.
