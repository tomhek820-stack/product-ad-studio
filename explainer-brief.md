# Technical explainer — How AI works
Format: 1080×1920, 9:16, 30 fps, 25 seconds. Arabic RTL.
Look: dark midnight navy, electric blue and cyan neon, luminous edges, restrained grid, glass-like technical panels.
Structure follows the givemotion explainer genre: one continuous world and one camera route, not three disconnected slides.

## Timed beats
- 0–2.5s: moving hook — «كيف يعمل الذكاء الاصطناعي؟»
- 2.5–8s: 01 جمع البيانات — text, images, audio and numeric examples are collected into a dataset.
- 8–14s: 02 تدريب النموذج — a neural-network diagram illuminates as weights learn patterns.
- 14–20s: 03 الاستنتاج — a new input is processed into a useful answer.
- 20–24s: wide recap — بيانات ← تدريب ← استنتاج.
- 24–25s: concise final hold while the music fades.

## Camera and transitions
One 3300px-wide diagram world; camera frames each step and moves left-to-right. Each camera hand-over takes 0.8s and lands on a beat detected by `givemotion audio`. The same glowing packet/route connects the stages. Main title fills most of the vertical screen width; card titles and labels remain large and centered.

## Audio
The page includes the requested 0.35-volume music element with a 1.5s fade-out. `scripts/fetch_music.py` tries a configured direct free-library URL or optional Free Music Archive API credentials; when no verifiable track is available, FFmpeg creates a temporary soft pulsing tone. The audio analysis output is used by `scripts/sync_beats.py` to set BPM/offset metadata and snap camera arrival moments to the nearest beat.
