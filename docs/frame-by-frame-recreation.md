# Frame-by-Frame Format Recreation

"Similar" means the same format, staging and motion, shot by shot — not the
same topic in another style. Substituting B-roll for an animated format (or
vice versa) fails.

## Legal reference analysis

Never download or repost another creator's video or assets. Work from what
you are authorised to see: transcript, on-screen text sequence, thumbnail /
public metadata, and your own or licensed video bytes if you have them.

With your own/licensed video: detect scene cuts (e.g. PySceneDetect),
extract a frame at each cut (ffmpeg), OCR frames if a tesseract binary is
available, and build the shot list from real cuts.

## Shot list (required before building)

| beat | ref time est. | layout zone | hero prop | on-screen phrase | animation in | transition | SFX |
|---|---|---|---|---|---|---|---|

Derive beat count from the on-screen phrase count (a typical animated
explainer runs ~1 phrase per 1.1s). Map your original script
phrase-for-phrase at the same cadence.

## Dark-stage format DNA (one common reference style)

- Dark near-black stage, faint grid, spotlight cones, sparkle particles;
  stage colour never changes.
- Hero zone upper 65%: one big prop centred, UI/plan card behind it,
  price/tag chip overlapping, UI bar below. Props pop/slide per beat.
- Caption pill at ~62% height: bold white text, dark fill, bright outline,
  phrase changes with speech (~1.1s), pop scale.
- Optional presenter bottom-right, waist-up, ~28% of frame height —
  an original character, never a copy of the reference creator's likeness.
  (Some audiences prefer no character at all; test it.)
- Hook prop + claim in frame 1; steps as UI cards; honest catch;
  comment/follow CTA at the end.

## Build rules

- One continuous stage; micro-beats every 1–1.2s (phrase + prop change),
  not 4s static scenes. Spring pop (damping ~11), slide-up props,
  counter/bar animations.
- Spell-check every phrase; fact-check the catch; omit unverified claims.
- QA: scene-detect your output (expect many micro-cuts), contact sheet
  side-by-side against the reference description, probe 1080×1920/30fps/
  audio, caption cadence count vs reference.
- AI-generated visuals: disclose in caption and use the platform's native
  AI label.
