# Review: video.html (1080x1920, 20.00 s)

Look at every image as a strict senior motion designer who did not write this page and has only the brief.
Judge what is on screen, not what the code meant.

## Images

- `overview.png`: 24 frames evenly spread. Does every beat of the brief happen, in order, at its time? Does each scene come from the last one (no hard swaps, no empty gaps)?
- `holds.png`: the frames viewers read (1.8s, 7.8s, 9.3s, 12.3s, 16.8s, 20.0s). Judge each as a poster: one clear focal point, type hierarchy and size, margins and alignment, color roles from the brief, nothing stray, cramped or cut off.
- `motion-1.png`: 3.8–4.7 s at 10 fps. Does it ease in and out (not linear, not snapping)? Does the outgoing thing leave before the incoming one lands on it? Is moving text readable? Any leftovers?
- `motion-2.png`: 7.8–8.7 s at 10 fps. Does it ease in and out (not linear, not snapping)? Does the outgoing thing leave before the incoming one lands on it? Is moving text readable? Any leftovers?
- `motion-3.png`: 10.8–11.7 s at 10 fps. Does it ease in and out (not linear, not snapping)? Does the outgoing thing leave before the incoming one lands on it? Is moving text readable? Any leftovers?
- `motion-4.png`: 12.8–13.7 s at 10 fps. Does it ease in and out (not linear, not snapping)? Does the outgoing thing leave before the incoming one lands on it? Is moving text readable? Any leftovers?
- `beats.png`: the brief's own moments, in order (from `brief.md`): 1.90s beat 1 middle; 3.67s beat 1 end; 6.50s beat 2 middle; 8.43s beat 2 end; 11.30s beat 3 middle; 13.27s beat 3 end; 17.00s beat 4 middle; 19.87s beat 4 end.

## The brief, beat by beat

For each beat, check its frames in `beats.png` against every word of it: is everything it names on screen, in the
stated colour, size and position, in the stated state (numbers, labels, which item is selected), by the time it says,
and is nothing extra there (an effect, a glow, a leftover from the last beat, a part cut by an old container)?

1. **0–3.8 s**: 1. **0.0–3.8s — The stuck idea.** Hero: «عندك فكرة... لكن من أين تبدأ؟» Establish the problem and the need for a starting point. 2. **4.4–8.6s — Put the idea into words.** Hero: «اكتب فكرتك بكلماتك أنت». Show the idea as a simple prompt. 3. **9.2–13.4s — AI idea generation.** Hero: «هنا يأتي MIRROR». Explain that the app generates new ideas from an initial thought. 4. **14.0–20.0s — Choose a direction.** Hero: «وسّع الفكرة. واختر اتجاهك». End on the MIRROR promise and keep the final frame visible through 20.0s. Between beats, use short clip-path cross-wipes. Outgoing and incoming scenes share …

2. **4.4–8.6 s**: 2. **4.4–8.6s — Put the idea into words.** Hero: «اكتب فكرتك بكلماتك أنت». Show the idea as a simple prompt. 3. **9.2–13.4s — AI idea generation.** Hero: «هنا يأتي MIRROR». Explain that the app generates new ideas from an initial thought. 4. **14.0–20.0s — Choose a direction.** Hero: «وسّع الفكرة. واختر اتجاهك». End on the MIRROR promise and keep the final frame visible through 20.0s. Between beats, use short clip-path cross-wipes. Outgoing and incoming scenes share the same edge so the frame never goes blank; incoming text waits until the wipe completes.

3. **9.2–13.4 s**: 3. **9.2–13.4s — AI idea generation.** Hero: «هنا يأتي MIRROR». Explain that the app generates new ideas from an initial thought. 4. **14.0–20.0s — Choose a direction.** Hero: «وسّع الفكرة. واختر اتجاهك». End on the MIRROR promise and keep the final frame visible through 20.0s. Between beats, use short clip-path cross-wipes. Outgoing and incoming scenes share the same edge so the frame never goes blank; incoming text waits until the wipe completes.

4. **14–20 s**: 4. **14.0–20.0s — Choose a direction.** Hero: «وسّع الفكرة. واختر اتجاهك». End on the MIRROR promise and keep the final frame visible through 20.0s. Between beats, use short clip-path cross-wipes. Outgoing and incoming scenes share the same edge so the frame never goes blank; incoming text waits until the wipe completes.


## check

```
video.html: 1080x1920 30fps 20.00s, 0 timed elements
motion  |▂▂▂▂▂▂▂▂▃▂▂▂▂▂▂▁▃▃▂▂▂▂▂▂▂▂▃▂▂▂▂▂▂▂▂▂▂|  (one mark = 0.5 s, taller = more of the picture changing)
         0   2   4   6   8   10  12  14  16  18  s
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
