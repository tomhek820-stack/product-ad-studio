# Review: video.html (1080x1920, 15.00 s)

Look at every image as a strict senior motion designer who did not write this page and has only the brief.
Judge what is on screen, not what the code meant.

## Images

- `overview.png`: 23 frames evenly spread. Does every beat of the brief happen, in order, at its time? Does each scene come from the last one (no hard swaps, no empty gaps)?
- `holds.png`: the frames viewers read (4.5s, 8.5s, 12.5s, 15.0s). Judge each as a poster: one clear focal point, type hierarchy and size, margins and alignment, color roles from the brief, nothing stray, cramped or cut off.
- `motion-1.png`: 1.8–2.7 s at 10 fps. Does it ease in and out (not linear, not snapping)? Does the outgoing thing leave before the incoming one lands on it? Is moving text readable? Any leftovers?
- `motion-2.png`: 5.3–6.2 s at 10 fps. Does it ease in and out (not linear, not snapping)? Does the outgoing thing leave before the incoming one lands on it? Is moving text readable? Any leftovers?
- `motion-3.png`: 9.8–10.7 s at 10 fps. Does it ease in and out (not linear, not snapping)? Does the outgoing thing leave before the incoming one lands on it? Is moving text readable? Any leftovers?
- `motion-4.png`: 13.8–14.7 s at 10 fps. Does it ease in and out (not linear, not snapping)? Does the outgoing thing leave before the incoming one lands on it? Is moving text readable? Any leftovers?
- No brief found: put `brief.md` next to the page or pass `--brief <file>` to get `beats.png`, the brief's beats at their own times.

## check

```
video.html: 1080x1920 30fps 15.00s, 0 timed elements
motion  |▁▁▁▃▄▂▁    ██▃▁    ██▂▁    ██|  (one mark = 0.5 s, taller = more of the picture changing)
         0   2   4   6   8   10  12  14  s
⚠ [missing-glyph] at 2.27–5.93s  section.scene.chat:nth-of-type(2) > div.layer-front:nth-of-type(3) > div.brand:nth-of-type(1)  "01 / 03"
    The font "Noto Sans Arabic" has no "/": this character is drawn in a fallback font (another face, weight and width).
    fix: Use characters the font has (a smaller, lowered "2" for "₂"; "->" or an SVG arrow for "→"), add a font file that covers them (an @font-face with the latin-ext file, for example), or pick a font that has them.
⚠ [missing-glyph] at 2.60–5.83s  section.scene.chat:nth-of-type(2) > div.layer-front:nth-of-type(3) > h2.tool-name  "ChatGPT"
    The font "Noto Sans Arabic" has no "C", "h", "a", "t", "G", "P", "T": these characters are drawn in a fallback font (another face, weight and width).
    fix: Use characters the font has (a smaller, lowered "2" for "₂"; "->" or an SVG arrow for "→"), add a font file that covers them (an @font-face with the latin-ext file, for example), or pick a font that has them.
⚠ [missing-glyph] at 6.27–9.97s  section.scene.mid:nth-of-type(3) > div.layer-front:nth-of-type(3) > div.brand:nth-of-type(1)  "02 / 03"
    The font "Noto Sans Arabic" has no "/": this character is drawn in a fallback font (another face, weight and width).
    fix: Use characters the font has (a smaller, lowered "2" for "₂"; "->" or an SVG arrow for "→"), add a font file that covers them (an @font-face with the latin-ext file, for example), or pick a font that has them.
⚠ [missing-glyph] at 6.60–9.90s  section.scene.mid:nth-of-type(3) > div.layer-front:nth-of-type(3) > h2.tool-name  "Midjourney"
    The font "Noto Sans Arabic" has no "M", "i", "d", "j", "o", "u", "r", "n", "e", "y": these characters are drawn in a fallback font (another face, weight and width).
    fix: Use characters the font has (a smaller, lowered "2" for "₂"; "->" or an SVG arrow for "→"), add a font file that covers them (an @font-face with the latin-ext file, for example), or pick a font that has them.
⚠ [missing-glyph] at 10.27–13.97s  section.scene.notion:nth-of-type(4) > div.layer-front:nth-of-type(3) > div.brand:nth-of-type(1)  "03 / 03"
    The font "Noto Sans Arabic" has no "/": this character is drawn in a fallback font (another face, weight and width).
    fix: Use characters the font has (a smaller, lowered "2" for "₂"; "->" or an SVG arrow for "→"), add a font file that covers them (an @font-face with the latin-ext file, for example), or pick a font that has them.
⚠ [missing-glyph] at 10.60–13.90s  section.scene.notion:nth-of-type(4) > div.layer-front:nth-of-type(3) > h2.tool-name  "Notion AI"
    The font "Noto Sans Arabic" has no "N", "o", "t", "i", "n", "A", "I": these characters are drawn in a fallback font (another face, weight and width).
    fix: Use characters the font has (a smaller, lowered "2" for "₂"; "->" or an SVG arrow for "→"), add a font file that covers them (an @font-face with the latin-ext file, for example), or pick a font that has them.
0 errors, 6 warnings
```

## Score it, then fix

Score 1-10, harshly (5 = flawed, 7 = competent, 9 = portfolio piece):

| | Score | Why (with times) |
|---|---|---|
| Brief: every beat, Must and Must not, in order and on time | | |
| Spec: exact colors, fonts, copy, format | | |
| Motion: easing, flow between beats, camera, rhythm | | |
| Craft: composition, typography, polish of every hold | | |
| Errors: stray marks, overlaps, cut-offs, leftovers, glitches | | |

Then write the five biggest visible problems with their times, fix them in the page, and run `givemotion review` again.
Stop when check has no errors and no row is below 8, or after two passes. Use the critic once, on the near-final cut.

## Critic prompt (for a sub-agent that has not seen the page)

A fresh reviewer finds what the author no longer sees. Give a sub-agent this, word for word:

```
You are a strict senior motion designer reviewing a video you did not make. Read the brief at /home/runner/work/product-ad-studio/product-ad-studio/out/brief.md
and look at every image in /home/runner/work/product-ad-studio/product-ad-studio/out/review: overview.png (the whole video), holds.png (the frames people read), the
motion-*.png strips (1 s at 10 fps) and beats.png (each brief beat at its own times). Do not read any code.
List, with times: every place the video departs from the brief (a beat late, missing or incomplete; a wrong
number, label, state, colour, size or position; anything on screen the brief did not ask for); every visible
error (stray or leftover marks, something cut by an old container, doubled or ghosted shapes, overlaps while one
thing leaves and the next arrives, text too close to the edge or smaller than the brief asks, unreadable moving
text, half-rolled digits); and the weakest holds as
designs. Then score brief, spec, motion, craft and errors from 1 to 10, harshly, and name the five fixes that would
raise the score most.
```
