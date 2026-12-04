# NOVA ONE — Product Ad Selection Report

## Output
- Vertical 9:16, 1080×1920, 30 fps, 12 seconds.
- H.264 MP4 + AAC audio, fast-start, target below 20 MB.
- Fictional concept smartphone campaign; no unverifiable technical claims.

## Repository checklist
- [x] Read `templates/cinematic-craft.md` in full.
- [x] Read `templates/cinematic-starter.html` in full and use its depth / camera / grain foundation.
- [x] Brand slug: `nova-one`.
- [x] Create `assets/brands/nova-one.md` because this identity did not exist.
- [x] Use `python3 scripts/get_music.py energetic` in CI; the repository creates a 150 BPM original synthetic track.
- [x] Create `templates/product-ad.md` because no matching general product-ad brief existed.
- [x] Build `out/video.html` from the cinematic starter's layout conventions, not from a blank canvas.

## Files created or updated
- `assets/brands/nova-one.md`: concept identity, palette, typography, claims policy.
- `templates/product-ad.md`: reusable product-ad structure and timing.
- `out/brief.md`: exact creative brief for review.
- `out/video.html`: 12-second composition using five timed scenes.
- `SELECTION.md`: this report.

## Required visual asset audit
| Scene | Hero copy | Icon | Two shapes | Illustration | Background |
|---|---|---|---|---|---|
| 1 | لحظتك تبدأ الآن | zap | blob-1 + circle-outline | phone | radial halo + grid |
| 2 | استعد للمختلف | camera | dots-grid + arrow-curve | person | radial halo + grid |
| 3 | NOVA ONE | battery | blob-2 + grid | phone | radial halo + grid |
| 4 | تصميم / تفاصيل / حضور | sparkles | blob-1 + arrow-curve | monitor | radial halo + grid |
| 5 | اكتشف NOVA ONE | target | blob-2 + circle-outline | phone | radial halo + grid |

Each scene has `.layer-back`, `.layer-mid`, and `.layer-front`; perspective; translateZ depth; background blur; and a spring-like cubic-bezier entrance. Icons are not repeated. All five scenes contain the five required visual categories.

## Cinematic craft
- Depth: back / mid / front planes at -380px, -140px and +35px, with a 1200px perspective and camera-like product float.
- Light: radial cyan light, selective glow, soft shadows and restrained film grain.
- Material: layered phone mockup with glass-like screen, luminous edges and controlled reflections.
- Physics: 250ms scale-3 / blur-20px text impacts with spring overshoot; stage shake and zoom punch.
- Continuity: NOVA ONE wordmark persists across all scenes; opening product silhouette returns in the end composition.
- Transitions: clipped scene reveals; no fade-only transitions.
- Sound: generated 150 BPM music, click on each impact and whoosh on transitions.

## Beat map
Detected target tempo: 150 BPM; expected interval approximately 0.4 seconds and first detected beat approximately 0.39 seconds. The seven hit times are aligned to the measured grid.
| Time | Beat | Event |
|---:|---:|---|
| 2.00s | 5 | First headline impact |
| 3.20s | 8 | NOVA ONE wordmark reveal |
| 5.20s | 13 | Keyword: تصميم |
| 5.60s | 14 | Keyword: تفاصيل |
| 6.00s | 15 | Keyword: حضور |
| 8.00s | 20 | Product payoff |
| 10.00s | 25 | Final NOVA ONE CTA |

Whoosh offsets: 4.80s, 7.60s and 9.60s. Click offsets: all seven impact times.

## Quality gate record
The GitHub Actions workflow is configured to run givemotion install/doctor, preflight validation, HTML check, transition snapshots, first-frame capture, two review passes, render, H.264/AAC encode, and ffprobe postflight checks. Final visual review and render status must be taken from the workflow run; this report does not claim a render has passed before CI completes.
