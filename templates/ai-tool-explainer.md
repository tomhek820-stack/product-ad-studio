# AI Tool Explainer — NOVA TECH

## Purpose
A 25-second vertical brand explainer introducing NOVA TECH as a company building practical AI tools. The video should communicate usefulness and clarity, not claim a specific unverified product feature.

## Delivery
- Canvas: 1080×1920 (9:16)
- Frame rate: 30 fps
- Duration: 25 seconds
- Language: Arabic RTL, with the exact English brand spelling NOVA TECH
- Safe area: keep key copy and logo away from top/bottom platform overlays

## Story structure and timing
| Time | Role | Message | Visual action |
|---|---|---|---|
| 0–3s | Hook | «فكرتك تستحق أدوات أذكى» | A luminous idea signal forms in a dark technical space; camera pushes toward it |
| 3–7s | Brand introduction | «هذه NOVA TECH» | Signal resolves into a premium NOVA TECH wordmark; cyan light traces the letters |
| 7–13s | Product category | «أدوات ذكاء اصطناعي تختصر الطريق» | Multiple credible AI tool panels assemble: prompt, generated output, workflow nodes, and data cards; no fake UI claims |
| 13–19s | Benefit | «من المهام المتكررة إلى أفكار أوضح» | A scattered workflow becomes a connected, ordered process; camera tracks the transformation |
| 19–23s | Brand payoff | «ذكاء عملي. إنجاز أسرع.» | Tool panels converge into a clean brand-centered composition |
| 23–25s | CTA / bookend | «اكتشف NOVA TECH» | Return to the opening signal, now resolved as the NOVA TECH identity |

## Visual language
- Midnight navy `#0a0e1a`, electric cyan `#00d4ff`, signal orange `#ff6b35`, white text.
- Premium product-design aesthetic: glass panels, fine grid, luminous data paths, restrained particles, soft reflections.
- Show believable AI product interactions without fabricating named features, metrics, testimonials, or customer logos.
- Maintain three depth planes in every scene: `.layer-back`, `.layer-mid`, `.layer-front`.
- Use perspective and `translateZ()`, background depth blur, selective glow, soft shadows, and spring-like `cubic-bezier()` motion.
- Use camera-led movement, morphing, or `clip-path` transitions; never rely on a plain fade.
- Keep a small NOVA TECH continuity anchor visible in each scene.

## Givemotion skills and pipeline
1. Use the repository's `templates/cinematic-starter.html` as the HTML/CSS foundation; copy it to `out/video.html` before adaptation.
2. Use `givemotion audio` on `assets/current-music.mp3` and write the detected BPM to `data-bpm`.
3. Use givemotion timeline / camera choreography to connect the scenes as one continuous visual world.
4. Validate with `givemotion check`, inspect snapshots, and render with `givemotion render`.
5. Verify the final MP4 is 1080×1920, 30 fps, and 25 seconds.

## Audio direction
Energetic but polished electronic / ambient technology bed. Use only a verifiably licensed track or the repository's documented fallback. Align key logo and scene transitions to detected beats.

## Quality gates
- Exact brand spelling and legibility.
- Arabic text is readable and correctly aligned RTL.
- No cropped content, overlaps, placeholder copy, or invented product claims.
- Every scene has depth, meaningful camera movement, and a purposeful transition.
- End card clearly identifies NOVA TECH and includes the CTA.
