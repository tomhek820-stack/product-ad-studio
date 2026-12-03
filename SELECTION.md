# MIRROR — Mixed Styles Video Selection

## Deliverable
- Duration: 28 seconds
- Canvas: 1080 × 1920 (9:16)
- Frame rate: 30 fps
- Encoding target: H.264 video + AAC audio, MP4, under 25 MB
- Platform: Instagram Reels

## Seven-point checklist
1. Read `templates/cinematic-craft.md` completely — done.
2. Read `templates/cinematic-starter.html` — done; used as the structural base.
3. Brand slug derived from MIRROR — `mirror`.
4. Created `assets/brands/mirror.md` — done.
5. Prepared tech soundtrack with `python3 scripts/get_music.py tech` in CI — required build step.
6. Read `templates/styles-library.md` and `templates/mixed-video.md` completely — done.
7. Built `out/video.html` from `templates/cinematic-starter.html` — done.

## Visual thread
A luminous electric-cyan circular ring (#00d4ff), the MIRROR lens, appears in all six styles. Midnight (#0a0e1a) remains the shared stage; orange (#ff6b35) is reserved for discovery accents.

## Six-scene sequence

| Time | Style | Story function | Transition |
|---|---|---|---|
| 0–3s | Kinetic Typography | Impact hook: «فكرتك التالية؟» | The cyan ring contracts into the explainer's idea node (morph) |
| 3–9s | Flat 2D / Explainer | Three simple steps: capture, expand, choose | The idea node becomes the first chart marker (match cut) |
| 9–15s | Data / Charts | Three ascending illustrative counts: 1 idea, 3 angles, 5 paths | The final chart ring becomes the 3D lens as the camera pushes through (camera pan / push) |
| 15–21s | 3D / Parallax | MIRROR wordmark with layered extrusion and parallax | The lens breaks into motes and travels into the particle field (morph) |
| 21–25s | Particles / Glow | Particles orbit and gather around the MIRROR mark | The particle ring locks into the final logo ring (match cut) |
| 25–28s | Logo Sting | Final logo, «جرّب MIRROR» CTA | Opening hook returns as a compact echo for the Bookend |

## Data integrity
The numbers 1, 3 and 5 are illustrative product-workflow steps, not customer, usage, speed, or performance statistics.

## Motion craft
- Every scene uses back / mid / front depth layers, perspective, Z offsets, background blur, and a controlled glow/shadow.
- Entrances use spring-like easing; transitions use morph, match cut, clip-path shape bridges, or camera movement. No plain fade transition.
- The particle passage is drawn procedurally on canvas with deterministic motion.
- The opening phrase returns in the final shot as the bookend.

## Audio
- Mood: tech.
- Source selection command: `python3 scripts/get_music.py tech`.
- One continuous soundtrack; transition accents are visual, avoiding unsupported external sound assets.
- BPM analysis and givemotion checks run in CI.

## Files created for this video
- `assets/brands/mirror.md` — new identity.
- `out/video.html` — six-style motion composition derived from the cinematic starter.
- `scripts/validate_mixed_video.py` — preflight and postflight delivery checks.
- `.github/workflows/mirror-video.yml` — branch-scoped render, validation, artifact upload and branch-only output commit.
