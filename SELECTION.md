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
| 0.0–3.8s | The stuck idea | عندك فكرة... لكن من أين تبدأ؟ |
| 4.4–8.6s | Put it into words | اكتب فكرتك بكلماتك أنت |
| 9.2–13.4s | AI idea generation | هنا يأتي MIRROR |
| 14.0–20.0s | Choose a direction | وسّع الفكرة. واختر اتجاهك. |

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

## Preflight diagnostics and corrections

### Check attempt 1
- `givemotion doctor`: passed without requiring the install fallback.
- Tech soundtrack generation and `givemotion audio`: passed; measured 90 BPM.
- `givemotion check`: 1 blocking `image-broken` error and 27 warnings.
- Root causes: page-relative image paths were incorrect; scene boundaries briefly overlapped; brand/tag placements entered the Reels safe-zone overlay; Cairo was not installed; several long holds had insufficient visible motion.

### Check attempt 2
- `givemotion check`: 2 blocking `image-broken` errors and 19 warnings.
- The remaining icon files `lightbulb.svg` and `message-square.svg` were repository placeholder files, not actual SVG artwork. They were replaced with verified Tabler assets `sparkles.svg` and `search.svg`.
- Inter was confirmed to lack Arabic glyph coverage. The workflow now installs `fonts-noto-core`; the page uses Noto Sans Arabic with Noto Naskh Arabic and Arial fallbacks.
- The brand anchor and scene elements were moved farther inside the platform safe area.
- Foreground, illustration, shapes and halo animations were strengthened to remove static holds.

The review stage has not yet completed successfully; do not treat the video as rendered or publish-ready until the next preflight review and final review/render run pass.

## First visual review — pass 1
- Result: 0 blocking errors, 15 warnings.
- The 15 warnings were missing glyphs caused by using one font for both Arabic and Latin text. The Arabic font did not contain Latin brand/tag letters or the Unicode ellipsis; Arial did not contain Arabic glyphs.
- Visual inspection of `overview.png`, `holds.png`, and the four motion strips found empty intervals at 3.8–4.4s, 8.6–9.2s and 13.4–14.0s; the final frame at 20.0s was also blank.
- The review found no brief file, so `out/brief.md` has been added with the timed story beats and per-scene requirements.
- Earlier text-covered warnings were addressed by moving each illustration below the subtitle area. The brand was moved further into the safe area.

## Corrections applied after first review
1. Arabic/Latin font separation: Noto Sans Arabic for Arabic text; Inter for English tags, brand and the MIRROR wordmark; replace Unicode ellipses with three periods and the em dash with a hyphen.
2. Cross-wipes: outgoing and incoming scenes now use matching clip-path edges over the same transition windows, eliminating black gaps.
3. Final hold: scene 4 stays visible at 100% (20.0s) instead of clipping to an empty frame.
4. Brief: add `out/brief.md` so review can verify the requested beats.
5. Layout: keep illustrations below subtitle text and maintain the MIRROR anchor inside the Reels safe area.

First-pass scores (harsh scale, 10 = portfolio-ready):
| Category | Score | Reason |
|---|---:|---|
| Brief | 7 | Correct four-part explanation, but the review had no brief file yet |
| Spec | 8 | Correct 9:16, 1080×1920, 30fps, duration and palette |
| Motion | 6 | Spring/parallax present, but cross-wipe gaps and blank end frame |
| Craft | 7 | Consistent visual language; illustration/text spacing needed refinement |
| Errors | 5 | 15 missing-glyph warnings and empty transition/end frames |

The second review must confirm that missing-glyph warnings and empty frames are gone before the final render is enabled.

## First review — pass 2 (after font, brief and cross-wipe corrections)
- Result: 0 blocking errors, 3 warnings.
- Remaining warnings: two subtitle overlaps and one English tag overlap during the first two cross-wipes (3.93–4.27s and 4.00–4.20s; 8.73–9.07s).
- Fix: delay each incoming scene's subtitle and tag until its cross-wipe completes, using a spring + clip-path reveal rather than a fade.
- The previous missing-glyph warnings, text-covered warnings, unsafe-zone brand warning, blank transition intervals and blank 20.0s end frame are no longer reported in this pass.
- The brief is now present at `out/brief.md`, and the review includes `beats.png`.

## First review — pass 3 corrections
- The latest report had 0 errors and 3 warnings: subtitle text overlapped during the first two cross-wipes, and the English tags briefly overlapped.
- Incoming hero, subtitle and tag animations now start only after the corresponding cross-wipe ends (4.45s, 9.25s and 14.05s).
- The review brief now treats the three 0.6s cross-wipes as transition intervals, not as content beats. Beat screenshots therefore land on settled, readable holds.

## First review — pass 4
- Result: 0 errors, 0 warnings, 1 style note (`same-ease`).
- The review images showed the first hero still blurred at 0.27s, the third-scene caption/tag still clipping at the 9.27s hold, and the transition paragraph was parsed as an extra fifth beat.
- The 12 entrances were using the same spring curve. The final correction shortens and unblurs the hero entrance, uses a distinct short caption easing, starts copy exactly after each wipe, and removes numeric transition ranges from the brief paragraph so the review sees exactly four beats.


## First review findings and corrective actions

The first automated check identified 2 broken image paths, Arabic glyph fallback warnings, a safe-zone warning on the wordmark, and low-motion holds. Corrective changes applied:
1. Copy icon, shape and illustration asset directories into `out/assets/` at build time and resolve HTML assets relative to the rendered HTML.
2. Replace Inter-only text rendering with an Arabic-capable system font stack (`Noto Naskh Arabic`, then Arial fallback).
3. Keep the brand wordmark within the top safe zone and preserve the bottom progress bar outside the UI-covered region.
4. Increase ongoing art, shape, subtitle and glass-card motion so scenes do not appear frozen.
5. Preserve the four-scene story, original Tabler-only icons and clip-path scene wipes.

FIRST_REVIEW_FIXES_APPLIED

## Second review refinements (before final passes)

Five high-impact refinements applied after comparing the page against the generated beat brief:
1. Corrected the timeline to the exact beat windows: 0.0–3.8s, 4.4–8.6s, 9.2–13.4s and 14.0–20.0s, with three 0.6s clip-path transition windows.
2. Corrected scene 1 icon to Tabler `sparkles.svg` and scene 2 to Tabler `search.svg`, matching the approved brief.
3. Varied hero entrance easing per scene rather than applying one cubic-bezier curve to every entrance.
4. Kept the last scene visible through the final frame at 20.0s, removing the previous final wipe-out.
5. Added independent easing to the foreground art float to vary the motion rhythm while preserving the layered parallax composition.


## FFPROBE_STATIC_TOOLING_FIX
The render job installs both ffmpeg-static and ffprobe-static and adds both binaries to GITHUB_PATH. This prevents the render validation step from failing with `ffprobe: command not found`.


## RETRIGGER_AFTER_FFPROBE_WORKFLOW_PATCH
The current final-render workflow now installs both FFmpeg and FFprobe static executables and exports their directory through GITHUB_PATH. Validation will be rerun against this workflow revision.
