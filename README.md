# MIZAJ COFFEE — 20-second product ad

A self-contained, asset-free coffee product ad rendered by Python + Pillow + FFmpeg.

## Creative
- Product: **MIZAJ COFFEE** (fictional creative name)
- Duration: 20 seconds
- Format: vertical 9:16, 1080×1920, 30 fps, H.264 MP4
- Look: warm espresso, caramel, cream and amber lighting
- Original vector product artwork, animated coffee beans, steam, typography and smooth crossfades
- Original synthesized ambient audio; no stock footage, paid APIs or external model downloads

## Render locally
```bash
python -m pip install -r requirements.txt
python render_ad.py --output output/mizaj-coffee-ad.mp4
```

## Render on GitHub
Push to `main` or run **Render Coffee Ad** from the Actions tab. The MP4 is uploaded as the `mizaj-coffee-ad` workflow artifact.
