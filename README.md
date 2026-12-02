# MIZAJ COFFEE — givemotion product ad

A 20-second premium coffee advertisement built as a native **givemotion** HTML/CSS composition.

## Creative direction
- **Product:** MIZAJ COFFEE
- **Format:** vertical 9:16, 1080 × 1920, 30 fps, 20 seconds
- **Palette:** espresso, roasted coffee, caramel, amber and cream
- **Lighting:** warm radial key light, soft glow, contact shadows and subtle grain
- **Motion:** steam, floating coffee beans, animated product pack, kinetic typography and smooth morph hand-offs
- **Audio:** original ambient bed synthesized locally with Python's standard library
- **Assets:** original HTML/CSS artwork; no stock footage, paid APIs or external AI model downloads

## Project files
- `video.html` — the full 20-second givemotion composition
- `brief.md` — creative brief and timed story beats
- `SELECTION.md` — selected genre and motion techniques
- `scripts/create_audio.py` — creates the original ambient soundtrack
- `out/video.mp4` — rendered final video (committed by GitHub Actions)

## Render
Requirements: Node.js 20+, FFmpeg, and a Chrome runtime installed by givemotion.

```bash
python scripts/create_audio.py
npx --yes givemotion install
npx --yes givemotion check video.html
npx --yes givemotion snapshot video.html
npx --yes givemotion review video.html
npx --yes givemotion render video.html -o out/video.mp4 --quality high
```

## GitHub Actions
Pushing source changes to `main` (or manually running **Render MIZAJ COFFEE Ad**) validates, reviews and renders the composition. The resulting `out/video.mp4` is committed back to `main` and also uploaded as a 14-day workflow artifact. The generated-video commit is excluded from the render trigger to prevent a loop.

The original Python/Pillow prototype remains in `render_ad.py`; the active deliverable is rendered by givemotion from `video.html`.
