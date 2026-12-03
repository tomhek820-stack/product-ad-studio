# MIRROR — 20-second Instagram Reels brief

## Format
- 1080×1920 vertical (9:16), 30fps, 20 seconds.
- H.264 MP4, AAC soundtrack, under 20MB, no watermark.
- Arabic RTL typography, midnight navy background, electric cyan accents, high contrast and platform-safe margins.
- No invented product capabilities: MIRROR is presented only as an AI app that helps generate ideas.

## Beats and exact timing
1. **0.0–3.8s — The stuck idea.** Hero: «عندك فكرة... لكن من أين تبدأ؟» Establish the problem and the need for a starting point.
2. **4.4–8.6s — Put the idea into words.** Hero: «اكتب فكرتك بكلماتك أنت». Show the idea as a simple prompt.
3. **9.2–13.4s — AI idea generation.** Hero: «هنا يأتي MIRROR». Explain that the app generates new ideas from an initial thought.
4. **14.0–20.0s — Choose a direction.** Hero: «وسّع الفكرة. واختر اتجاهك». End on the MIRROR promise and keep the final frame visible through 20.0s.

The 0.6-second intervals 3.8–4.4s, 8.6–9.2s and 13.4–14.0s are dedicated cross-wipe transitions between beats. Outgoing and incoming scenes share the same clip-path edge so the frame never goes blank; incoming text waits until the wipe completes.

## Mandatory visual assets per scene
- Scene 1: Tabler sparkles icon; blob-1 and circle-outline shapes; person illustration; hero line; layered navy/grid background.
- Scene 2: Tabler search icon; blob-2 and dots-grid shapes; phone illustration; hero line; layered navy/grid background.
- Scene 3: Tabler brain icon; blob-1 and grid shapes; neural-net illustration; hero line; layered navy/grid background.
- Scene 4: Tabler target icon; blob-2 and circle-outline shapes; monitor illustration; hero line; layered navy/grid background.

## Motion
- Spring-like hero entrances and floating foreground artwork.
- 3D depth, parallax, camera push and shape drift for cinematic movement.
- Cross-wipe transitions use clip-path; no fade-only transitions.
- No blank interval between scenes; final scene remains visible at the 20-second endpoint.

## Audio
Tech soundtrack selected with `python3 scripts/get_music.py tech`; music is analyzed for BPM before rendering.
