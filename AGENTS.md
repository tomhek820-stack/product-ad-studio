# Product Ad Video Agent

You are working in a repository that uses givemotion as the video engine.

## Environment setup (run once per session, before any render)
Before rendering, make sure the system has ffmpeg and a Chromium browser:
- If `ffmpeg -version` fails, run: `sudo apt-get update && sudo apt-get install -y ffmpeg` (or `apt-get install -y ffmpeg` if already root).
- If Chromium/Puppeteer is missing, run: `npx puppeteer browsers install chrome`.
- Verify with `ffmpeg -version` and `npx puppeteer browsers list`.

## When asked to create a video:
1. Read the user's brief: product name, key message, duration, tone.
2. Run `npx givemotion init .` if the project is not yet initialized.
3. Write the video scenes using givemotion (HTML/CSS-based).
   - Use `references/genres/promo.md` for product ads.
   - Use `references/techniques/` for transitions, text reveals, shapes, etc.
4. Run `npx givemotion check` to catch layout/timing issues.
5. Run `npx givemotion snapshot` to view key frames. Fix anything broken.
6. Run `npx givemotion render` to produce `out/video.mp4`.
7. Ensure `out/video.mp4` is NOT ignored (`.gitignore` allows it explicitly).
8. Commit the result, including `out/video.mp4` and a short `SELECTION.md`
   explaining which genres/techniques you used and why.
9. Report back to the user with the path to the video.

## Rules
- Use only local assets and the givemotion engine. No external video APIs.
- When the user asks for a change, only modify what they asked about.
- givemotion re-renders only the changed segments, so small fixes are fast.
- If a render fails due to missing tools, install them per "Environment setup" and retry.
