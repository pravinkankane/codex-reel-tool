# Remotion Reel Production

Build a vertical Reel (1080×1920, 30fps, 25–45s) in Remotion from distinct
real-motion B-roll, cuts of your own video, or a matched reference format.

## Gates (fail = do not call it ready)

1. **Audience lock** — language, currency, spelling and angle for the target
   audience, decided before production.
2. **Hook & retention** — outcome/curiosity hook in the first 2 seconds,
   understandable muted; open loop closed only at the end; visual change
   every 2–4s; payoff + question in the final 3s. Weak hook = rewrite.
3. **Script-matched B-roll** — each spoken beat gets distinct, visually
   matching footage chosen line by line. Repetitive or generic stock
   (especially generic robot/AI-head filler, opening included) fails QA.
   Search stock with concrete nouns from the script line, not "technology".
   Swap test: if two clips could swap places unnoticed, one is wrong.
4. **Voiceover** — locked voice per channel, chosen by same-script
   auditions; slower controlled pace, numbers spelled out, broadcast
   processing (~-14 LUFS, music ducked). A voice that is "just ok" fails.
5. **Spelling & idiom** — spell-check every on-screen word frame by frame;
   check idiom direction (a hook must not say the opposite of the claim).
6. **End callout** — spoken + on-screen follow/subscribe in the final
   3–5s. No callout, no publish.
7. **Rights** — original, brand-owned, commercially permitted AI-generated
   or properly licensed assets only. Keep an asset register: name, source,
   URL, licence, date. Never present AI visuals as genuine footage.
8. **AI disclosure** — caption disclosure plus the platform's native AI
   label, verified on the published post.

## Render reliability

- Pre-trim B-roll to the exact scene segment, 1080×1920, 30fps, yuv420p,
  keyframe every second, faststart — before Remotion sees it. This avoids
  compositor "no frame found at position" failures.
- Never rerun a failed render unchanged; change something first.
- Serialize heavy renders (concurrency 1) on small machines; chunked
  rendering recovers compositor failures.
- A zooming still is not B-roll, however it is labelled.

## Publishing

- Verify destination account, caption, dimensions, disclosures and that the
  exact post is not already live before publishing. Publish once; on an
  uncertain result, check recent posts before any retry — no silent
  auto-retry, no duplicates.
- Confirm success only from the post URL read back after publishing.
