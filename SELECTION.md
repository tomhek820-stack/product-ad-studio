# NEURA — Impact / Drop Selection Report

## Output
- Format: vertical 9:16, 1080×1920, 30fps, 12 seconds.
- Delivery: H.264 MP4, AAC audio, fast-start, target below 20MB.
- Brand: NEURA, conceptual AI assistant. No fabricated performance statistics.

## Files created or updated
- `assets/brands/neura.md`: new identity, requested palette, typography and brand rules.
- `out/video.html`: rebuilt from the visual conventions of `templates/cinematic-starter.html`, with a complete Impact/Drop composition.
- `assets/current-music.mp3`: generated energetic 150 BPM bass track using `python3 scripts/get_music.py energetic`.
- `assets/neura-mix.mp3`: music mixed with click and whoosh effects.
- `out/video.mp4`: final encoded social-video master.
- `out/video-metadata.json`: machine-readable output validation.
- `assets/music-analysis.txt`: Givemotion audio analysis.

## Impact techniques and implementation
- White impact frames: full-frame white flash at each hit, two 30fps frames (approximately 66.7ms).
- Screen shake: keyframed stage translation on every impact.
- Text slam: each headline starts at scale(3), blur(20px), opacity 0 and resolves to scale(1), blur(0), opacity 1 over 250ms with cubic-bezier(.2,1.4,.4,1).
- RGB split: red/cyan text-shadow active for approximately 100ms at each hit.
- Flash: full-screen white layer synchronized with impact frames.
- Zoom punch: stage scales from 1 to 1.08 and returns over 300ms.
- Motion blur: the slam starts blurred and resolves sharply; depth layers use background blur.
- Parallax: separate back, mid and front layers at different translateZ depths.
- Click SFX: mixed at every impact.
- Whoosh SFX: mixed at transitions.
- Cinematic craft: radial light, restrained glow, film grain, depth, parallax and one focal action at a time.

## Beat map
Detected tempo: 150 BPM (149.974 BPM measured); one beat = 60/150 = 0.4 seconds. First detected beat/downbeat offset = 0.39 seconds. The listed impact timestamps land on the corresponding detected beats.
| Time | Beat | Event |
|---:|---:|---|
| 2.00s | 5 | First title / opening impact |
| 3.20s | 8 | NEURA hero reveal |
| 5.20s | 13 | First keyword: يفهم |
| 5.60s | 14 | Second keyword: ينظّم |
| 6.00s | 15 | Third keyword: ينفّذ |
| 8.00s | 20 | Main AI benefit reveal |
| 10.00s | 25 | Final CTA impact |

Transitions: whoosh at 4.80s, 7.60s and 9.60s.
SFX: click at all seven impact times. The opening remains visually restrained for the first 2 seconds. Each keyword card uses a high-contrast white backing above the impact flash.

## Validation
The GitHub Actions workflow runs:
1. `npx givemotion check out/video.html`
2. `npx givemotion snapshot out/video.html --max 8 --sheet-only`
3. Givemotion render.
4. FFmpeg H.264/AAC encode and ffprobe assertions for duration, dimensions, frame rate and file size.

Only report the final render as ready to publish after the workflow completes successfully and the output assertions pass.
