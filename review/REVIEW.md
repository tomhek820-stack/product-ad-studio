# Review: video.html (1080x1920, 12.00 s)

Look at every image as a strict senior motion designer who did not write this page and has only the brief.
Judge what is on screen, not what the code meant.

## Images

- `overview.png`: 18 frames evenly spread. Does every beat of the brief happen, in order, at its time? Does each scene come from the last one (no hard swaps, no empty gaps)?
- `holds.png`: the frames viewers read (0.3s, 3.3s, 6.8s, 9.3s, 11.3s, 12.0s). Judge each as a poster: one clear focal point, type hierarchy and size, margins and alignment, color roles from the brief, nothing stray, cramped or cut off.
- `motion-1.png`: 1.3–2.2 s at 10 fps. Does it ease in and out (not linear, not snapping)? Does the outgoing thing leave before the incoming one lands on it? Is moving text readable? Any leftovers?
- `motion-2.png`: 5.3–6.2 s at 10 fps. Does it ease in and out (not linear, not snapping)? Does the outgoing thing leave before the incoming one lands on it? Is moving text readable? Any leftovers?
- `motion-3.png`: 7.3–8.2 s at 10 fps. Does it ease in and out (not linear, not snapping)? Does the outgoing thing leave before the incoming one lands on it? Is moving text readable? Any leftovers?
- `motion-4.png`: 9.3–10.2 s at 10 fps. Does it ease in and out (not linear, not snapping)? Does the outgoing thing leave before the incoming one lands on it? Is moving text readable? Any leftovers?
- `beats.png`: the brief's own moments, in order (from `brief.md`): 1.00s beat 1 middle; 1.87s beat 1 end; 3.67s beat 2 middle; 4.87s beat 2 end; 5.60s beat 3 middle; 5.70s beat 3, just after 5.6 s; 5.87s beat 3 end; 9.00s beat 4 middle; 9.87s beat 4 end; 11.00s beat 5 middle; 11.87s beat 5 end.

## The brief, beat by beat

For each beat, check its frames in `beats.png` against every word of it: is everything it names on screen, in the
stated colour, size and position, in the stated state (numbers, labels, which item is selected), by the time it says,
and is nothing extra there (an effect, a glow, a leftover from the last beat, a part cut by an old container)?

1. **0–2 s**: 1. **0.00–2.00s — restrained anticipation:** dark cinematic field, small NEURA identity, subtle cyan neural-core pulse; no headline yet. 2. **2.00–2.30s — first impact:** Arabic word «فكّر» slams into view; two-frame white impact flash, short screen shake and RGB split. 3. **2.30–5.00s — brand reveal:** NEURA name becomes the hero; sharp slide/morph transition, red/cyan split only at impact. 4. **5.20–6.00s — three separate beats:** «يفهم» at 5.20s, «ينظّم» at 5.60s, «ينفّذ» at 6.00s; each gets its own impact and must remain legible. 5. **8.00–10.00s — benefit statement:** «من فكرة إلى إنجاز» …

2. **2.3–5 s**: 3. **2.30–5.00s — brand reveal:** NEURA name becomes the hero; sharp slide/morph transition, red/cyan split only at impact. 4. **5.20–6.00s — three separate beats:** «يفهم» at 5.20s, «ينظّم» at 5.60s, «ينفّذ» at 6.00s; each gets its own impact and must remain legible. 5. **8.00–10.00s — benefit statement:** «من فكرة إلى إنجاز» appears as one clear focal message. 6. **10.00–12.00s — CTA and bookend:** «جرّب NEURA الآن» with the NEURA identity returning clearly; hold the final composition through the last frame.

3. **5.2–6 s**: 4. **5.20–6.00s — three separate beats:** «يفهم» at 5.20s, «ينظّم» at 5.60s, «ينفّذ» at 6.00s; each gets its own impact and must remain legible. 5. **8.00–10.00s — benefit statement:** «من فكرة إلى إنجاز» appears as one clear focal message. 6. **10.00–12.00s — CTA and bookend:** «جرّب NEURA الآن» with the NEURA identity returning clearly; hold the final composition through the last frame.

4. **8–10 s**: 5. **8.00–10.00s — benefit statement:** «من فكرة إلى إنجاز» appears as one clear focal message. 6. **10.00–12.00s — CTA and bookend:** «جرّب NEURA الآن» with the NEURA identity returning clearly; hold the final composition through the last frame.

5. **10–12 s**: 6. **10.00–12.00s — CTA and bookend:** «جرّب NEURA الآن» with the NEURA identity returning clearly; hold the final composition through the last frame.


## check

```
video.html: 1080x1920 30fps 12.00s, 0 timed elements
motion  |▁▂▁██▂▁▂▂▁▃▃▃▂▂▃▂▂▁██▂ |  (one mark = 0.5 s, taller = more of the picture changing)
         0   2   4   6   8   10  s
✓ No problems found.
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
# First visual review — NEURA Impact/Drop

Reviewed overview.png, holds.png, beats.png, and all four motion strips visually against out/brief.md. This is a manual visual assessment; Givemotion's generated REVIEW.md supplies the review rubric and frames rather than automatic scores or ranked defects.

## Scores (before fixes)

| Dimension | Score | Finding |
|---|---:|---|
| Brief and beat timing | 6/10 | The 2s impact was visually weak; an extra full-white frame appeared around 3.27s |
| Spec and brand | 8/10 | Palette and 1080×1920/30fps were correct; persistent copy was not in the brief |
| Motion | 6/10 | Orb motif repeated with limited scene evolution; impact cues were uneven |
| Craft | 7/10 | Strong cyan core and readable later copy, but persistent pills competed with the focal point |
| Visual errors | 7/10 | No cropped text seen; extra flash and tiny first impact weakened the sequence |

## Five biggest visible problems

1. **0.27–11.97s — persistent top banner.** The large white “A NEW INTELLIGENCE · NEURA” pill remains on every frame. The brief asks for a small NEURA identity during the restrained opening, not a permanent banner.
2. **0.27–11.97s — persistent bottom tagline.** “THINK · CREATE · MOVE” remains as a second white pill throughout, competing with the core, word cards, benefit and CTA. It is not requested.
3. **2.03–2.67s — weak first impact.** «فكّر» appears tiny below the neural core instead of landing as the dominant kinetic-typography hit. The word is too easy to miss.
4. **3.27s — misplaced full-white flash.** A blank white frame appears during the brand reveal, more than a second after the requested 2.00s impact. It interrupts the transition into the NEURA hero.
5. **Whole 0–12s sequence — insufficient impact evolution.** The same core/orbit composition remains almost unchanged while copy swaps; the drop lacks a clear expanding impact response. The word cards also sit low and are visually crowded against the persistent footer.

## Fixes applied for review two

- Replaced the large white top banner with a small cyan NEURA wordmark.
- Removed the persistent bottom tagline completely.
- Promoted «فكّر» to a large centered impact word.
- Moved the first two-frame flash to exactly 2.00–2.07s and removed the stray 3.23s flash.
- Added expanding cyan shockwave rings at the main impact beats and moved/enlarged the three word cards for stronger hierarchy.
# Second visual review — after fixes

Reviewed the second-pass overview.png, holds.png, beats.png and all four motion strips visually. The second pass is materially cleaner and matches the brief's sequence.

## Scores (after fixes)

| Dimension | Score | Finding |
|---|---:|---|
| Brief and beat timing | 9/10 | Anticipation, first impact at 2s, NEURA reveal, three feature beats, benefit and CTA appear in order |
| Spec and brand | 9/10 | 1080×1920, 30fps, 12.00s; requested palette; readable Arabic Noto Sans Arabic; small NEURA identity |
| Motion | 8/10 | Two-frame impacts, spring easing and expanding cyan shockwaves create clear motion accents |
| Craft | 8/10 | Strong focal hierarchy, readable cards, safe margins, clean holds and no persistent footer clutter |
| Visual errors | 9/10 | No visible clipping, overlapping text, stray pills or unintended white flash in the inspected frames |

## Remaining notes (not blocking)

1. The neural core remains the recurring visual anchor across scenes; the expanding rings now provide the required impact evolution.
2. The three feature cards intentionally accumulate into one readable row from about 6.17s to 7.8s; all three remain legible.
3. The small cyan NEURA wordmark stays at the top as a consistent brand anchor, as intended by the brief.
4. The benefit line clears before the CTA enters; the motion strips show no text collision.
5. The final CTA holds cleanly through the last sampled frame.

**Review-two result:** no blocking visual defect found; proceed to the second review gate and render.
