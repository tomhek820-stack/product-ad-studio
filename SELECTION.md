# MIRROR — Ultramotion Explainer Selection

## Output target
- 9:16, 1080×1920, 30fps, 20 seconds.
- Instagram Reels safe areas; H.264 MP4, AAC audio, under 20MB.
- Arabic RTL explanatory motion graphic.

## Mandatory checklist from AGENTS.md
1. Read `templates/cinematic-craft.md`: complete.
2. Read `templates/cinematic-starter.html`: complete; `out/video.html` adapts its 3D depth, radial-light, grain, spring and camera foundation.
3. Brand slug: `mirror`.
4. `assets/brands/mirror.md`: created because it did not exist.
5. Music: `assets/music/tech/tech-01.mp3` exists; run `python3 scripts/get_music.py tech` to create `assets/current-music.mp3`.
6. Ultramotion template: `explain-a-number` (Flat Animation Explainer) selected from the 65 template folders because it is designed for narrated explainers. Read its TEMPLATE.md and `planets-gap` sample page/script/story files; original sample story is not reused.
7. Starter: adapted the cinematic starter foundation rather than a blank page.

## Story
| Time | Scene | Hero message |
|---|---|---|
| 0–5s | The stuck idea | عندك فكرة… لكن من أين تبدأ؟ |
| 5–10s | Put it into words | اكتب فكرتك بكلماتك أنت |
| 10–15s | AI idea generation | هنا يأتي MIRROR |
| 15–20s | Choose a direction | وسّع الفكرة. واختر اتجاهك. |

## Per-scene asset audit
Each scene has a unique Tabler icon from `assets/icons/tabler/`, two or more shape files from `assets/shapes/`, one illustration from `assets/illustrations/`, a hero line, and layered gradient/grid background. No icon library is mixed in.
- Scene 1: lightbulb; blob-1 + circle-outline (dots-grid mid layer); person.
- Scene 2: message-square; blob-2 + dots-grid (grid + arrow-curve mid layer); phone.
- Scene 3: brain; blob-1 + grid (circle-outline + arrow-curve mid layer); neural-net.
- Scene 4: target; blob-2 + circle-outline (dots-grid + grid mid layer); monitor.

## Motion and transitions
- Element entrances use spring-like cubic-bezier easing.
- Cinematic camera push and parallax use separated Z-depth layers, perspective and background blur.
- Scene changes use clip-path wipes; no plain fade-only transitions.
- MIRROR wordmark is the continuity anchor.

## Audio
- Mood: tech. Use `python3 scripts/get_music.py tech`, which selects the repository's tech library track and writes `assets/current-music.mp3`.
- Givemotion audio analysis writes the detected BPM into the HTML `data-bpm` value.

## Review record
- Required sequence: `npx givemotion doctor` (install and repeat only if needed); `npx givemotion check out/video.html`; `npx givemotion snapshot out/video.html --transitions`; `npx givemotion still out/video.html -t 0 -o review/first-frame.png`; `npx givemotion review out/video.html` twice.
- First review is the preflight gate. Its worst five issues must be fixed in the HTML before final phase. The second review is recorded after corrections.
- Render only after the second review and checks pass.
