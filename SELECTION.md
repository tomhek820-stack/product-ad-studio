# NOVA TECH — Selection & Production Notes

## Files created
- `assets/brands/nova-tech.md`: created because the brand file did not exist; derived from the `تقنية / AI` row in `AGENTS.md`.
- `templates/ai-tool-explainer.md`: created because no matching AI-tool explainer template existed.
- `out/video.html`: replaced the prior brand composition with NOVA TECH, using the depth-layer and motion foundation of `templates/cinematic-starter.html`.
- `SELECTION.md`: this production record.

## Cinematic craft
- Three depth planes: `.layer-back`, `.layer-mid`, and `.layer-front`, with perspective, separate `translateZ()` values, and background blur.
- Radial lighting, subtle film grain, restrained cyan/orange glow, and soft glass-panel shadows.
- Spring-like `cubic-bezier()` motion and animated `clip-path` scene transitions, not fade-only cuts.
- NOVA TECH is the continuity anchor; the opening signal motif returns in the closing brand reveal.
- Five timed beats over 25 seconds, with one principal visual message per scene.

## Givemotion
- `gm.timeline()` choreographs timed scenes and staggered interface reveals.
- CI analyzes `assets/current-music.mp3` with `givemotion audio` and writes detected BPM into the composition.
- CI runs `givemotion check`, captures snapshots, and renders the final MP4.

## Audio
The current track is documented in `assets/music-meta.json` as DURU-AI CC0 BGM under CC0 1.0 Universal. It is suitable for a technology explainer and requires no attribution. The pipeline prepares `assets/current-music.mp3` and its render-root copy under `out/assets/`.

## Delivery
1080×1920, 9:16, 30 fps, 25 seconds. Output: `out/video.mp4`.
