# Product Ad Studio + AI Technical Explainer

This repository contains a givemotion product ad and a separate 25-second Arabic technical explainer.

## AI explainer
- `explainer.html` — 1080×1920, 9:16, 30 fps, 25 seconds.
- `explainer-brief.md` — creative direction and timed stages.
- `scripts/fetch_music.py` — downloads a CC0 1.0 background track from the DURU-AI CC0 music library using `requests` by default; accepts a configured free-library URL or optional Free Music Archive API; FFmpeg fallback if unavailable.
- `scripts/sync_beats.py` — reads `givemotion audio` analysis and aligns camera arrivals to detected beats.
- `assets/music.mp3` — soundtrack generated/downloaded during CI.
- `out/video.mp4` — final rendered video committed by GitHub Actions.

The explainer uses one continuous diagram world and a left-to-right camera route:
1. جمع البيانات
2. تدريب النموذج
3. الاستنتاج

Visual style: dark navy, electric blue/cyan neon, luminous data nodes, neural-network diagram and a clear input/output inference panel.

## Audio configuration
To use a specific free track, add a direct downloadable URL as the repository Actions secret `MUSIC_URL`. Set optional repository variables `MUSIC_BPM`, `MUSIC_SOURCE`, and `MUSIC_LICENSE_NOTE`. The download script also supports `FMA_API_KEY` (secret) plus `FMA_TRACK_ID` (variable). Verify the selected track's license and attribution terms before publishing.

If no verified track URL/API credentials are configured, FFmpeg creates a temporary soft 120-BPM pulsing tone so the render can complete; it is not represented as a licensed music-library track.

## Render locally
```bash
python -m pip install requests
python scripts/fetch_music.py
npx --yes givemotion install
npx --yes givemotion check explainer.html
npx --yes givemotion audio assets/music.mp3
# Save the audio analysis to assets/music-analysis.txt, then:
python scripts/sync_beats.py
npx --yes givemotion render explainer.html -o out/video.mp4 --quality high
```

The original MIZAJ COFFEE composition remains in `video.html`; the active explainer render uses `explainer.html`.

## Impact / Drop pipeline quality gates

The NEURA Impact/Drop workflow uses `scripts/validate_impact_drop.py` as a reusable two-phase quality gate:

```bash
python3 scripts/validate_impact_drop.py --phase preflight
python3 scripts/validate_impact_drop.py --phase postflight
```

Preflight checks the 9:16 canvas and duration, required impact animation techniques, the seven impact timestamps against the analyzed 150-BPM beat grid, and click/whoosh SFX offsets against the workflow mix. Postflight uses `ffprobe` to verify H.264/AAC, 1080×1920, 30 fps, 12 seconds, and the 20 MB ceiling. CI runs both phases around the render so a visually incomplete source or an invalid final MP4 cannot be marked ready.
