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
Target tempo: 150 BPM; one beat = 60/150 = 0.4 seconds. Downbeat offset = 0 seconds.
| Time | Beat | Event |
|---:|---:|---|
| 1.20s | 3 | First title / opening impact |
| 3.20s | 8 | NEURA hero reveal |
| 6.00s | 15 | First benefit impact |
| 6.80s | 17 | Second benefit impact |
| 7.60s | 19 | Third benefit impact |
| 9.20s | 23 | Power statement |
| 10.40s | 26 | Final CTA impact |

Transitions: whoosh at 2.80s, 5.60s and 8.80s.
SFX: click at all seven impact times.

## Validation
The GitHub Actions workflow runs:
1. `npx givemotion check out/video.html`
2. `npx givemotion snapshot out/video.html --max 12 --sheet-only`
3. Givemotion render.
4. FFmpeg H.264/AAC encode and ffprobe assertions for duration, dimensions, frame rate and file size.

Only report the final render as ready to publish after the workflow completes successfully and the output assertions pass.
