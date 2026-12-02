# Product Video Studio — Agent Instructions

## ⛔ قائمة تحقق إلزامية قبل كتابة أي سطر كود

قبل أن تبدأ كتابة الفيديو، **اطبع في ردك** هذه القائمة وأجب عن كل بند:
1. [ ] قرأت `templates/cinematic-craft.md` بالكامل
2. [ ] قرأت `templates/cinematic-starter.html` وسأنسخ أنماطه
3. [ ] اخترت القالب من `templates/`
4. [ ] قرأت `assets/brand.md`
5. [ ] جهّزت الموسيقى بـ `python3 scripts/get_music.py`

**لا تكتب أي HTML حتى تُظهر هذه القائمة للمستخدم.**

## الخطوات الإلزامية
1. **ابدأ من `templates/cinematic-starter.html` كنسخة أساس**. لا تبدأ من صفحة بيضاء. انسخه إلى `out/video.html` ثم عدّله.
2. **كل مشهد يجب أن يحتوي على الأقل على**:
   - 3 طبقات عمق (`.layer-back` / `.layer-mid` / `.layer-front`)
   - `perspective` على `body` أو الحاوية
   - `filter:blur()` على الخلفية (2-6px)
   - `text-shadow` أو `box-shadow` مع توهج على العنصر البطل
   - `cubic-bezier` مع ارتداد للحركة (مثل `.spring-in`)
   - `transform:translateZ()` لخلق عمق
3. **الانتقالات**: استخدم `clip-path` أو `morph` أو حركة كاميرا. **يُمنع** استخدام `fade` المجرد أو `transition:opacity` وحده.
4. **حبيبات فيلم + تدرج شعاعي**: موجودة في `cinematic-starter.html`، احتفظ بها.
5. **الصوت**: `python3 scripts/get_music.py` ثم `npx givemotion audio assets/current-music.mp3`، ثم ضع BPM في `data-bpm`.
6. **الفحص**:
   - `npx givemotion check out/video.html`
   - `npx givemotion snapshot out/video.html` — إذا بدت الإطارات مسطحة، **أعد الكتابة من `cinematic-starter.html`**.
7. **الرندر**: `npx givemotion render out/video.html -o out/video.mp4`
8. **الرفع**: أنشئ `SELECTION.md` يعدد فيه كيف طبقت كل بند من cinematic-craft، وارفع.

## القاعدة الذهبية
**فيديو يبدو كعرض شرائح = فشل.** إذا لم تستطع تحقيقه من HTML/CSS، استخدم `three.js` عبر givemotion لتوليد 3D حقيقي.
