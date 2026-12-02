# Loop Transform — TIDYFLOW

## Purpose
Create a 20-second seamless-loop product film for a technology organization tool. The visual narrative is a single continuous transformation from deliberate visual chaos into a calm, useful system and back to the exact opening composition.

## Delivery contract
- Canvas: 1080×1920 (9:16)
- Frame rate: 30 fps
- Duration: exactly 20 seconds (600 frames)
- Loop: first and final sampled frames must match visually; no fade to black.
- Midpoint: the fully organized composition is reached at t=10.00s.
- Sound: use a track selected from `assets/music/tech/`; soundtrack must be trimmed/looped to fit the 20-second render.

## Timeline
| Time | State | Visual direction |
|---|---|---|
| 0.00–2.50s | Chaos | Cards, task labels, snippets, and color chips drift at different depths; deliberate overlap and sharp color contrast |
| 2.50–6.50s | Gathering | Motion paths pull each object toward its final grid slot; rotations dampen and spacing becomes consistent |
| 6.50–9.90s | Alignment | Panels snap into a clear hierarchy; cyan connection lines and subtle ripples confirm alignment |
| 10.00s | Ordered peak | Every item is aligned in a balanced dashboard; visual noise is removed |
| 10.10–13.50s | Hold with life | A progress indicator, cursor pulse, and soft camera drift keep the organized state alive |
| 13.50–17.50s | Reverse transformation | The system loosens; cards detach in a controlled reverse choreography |
| 17.50–19.80s | Return to chaos | Original offsets, rotations, colors, and overlaps are restored |
| 19.80–20.00s | Loop seam | Hold the exact opening pose; no opacity or camera discontinuity |

## Motion system
- Use the supplied `templates/cinematic-starter.html` as the base; copy it to `out/video.html` before editing.
- Keep three depth planes: `.layer-back`, `.layer-mid`, and `.layer-front`.
- Use `perspective`, `translateZ()`, background `filter: blur()`, selective glow, soft shadows, and spring-like `cubic-bezier()` easing.
- Use a single 20-second animation cycle with matching chaos keyframes at 0%, 99.8%, and 100%; the midpoint keyframe at 50% is the organized state.
- Each object must return to its exact original transform and styling at the loop seam.
- Avoid generic fade-only transitions. Use transforms, clip-path reveals, morph-like alignment, and parallax.

## Sound
- Select from `assets/music/tech/` only.
- Run `npx givemotion audio assets/current-music.mp3` and record detected BPM in `data-bpm`.
- Keep the music below the visual message; align the central snap and micro-interactions to the beat.

## Validation
1. `npx givemotion check out/video.html`
2. `npx givemotion snapshot out/video.html --max 8 --sheet-only`
3. `npx givemotion render out/video.html -o out/video.mp4 --quality high`
4. Verify 1080×1920, 30 fps, 20 seconds, and a non-black final frame.
5. Compare first and final decoded frames; if the loop seam is visible, correct the animation keyframes before accepting the render.
