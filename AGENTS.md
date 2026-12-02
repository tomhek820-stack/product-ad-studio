# Product Video Studio — Agent Instructions

هذا المستودع مصنع فيديو موشن جرافيك. الهدف: فيديو يبدو سينمائيًا وواقعيًا، وليس لقطات مسطحة.

## قواعد إلزامية قبل أي فيديو:
1. **اقرأ `templates/cinematic-craft.md` بالكامل.** كل مشهد يجب أن يلتزم بقواعد العمق والضوء والمادة والفيزياء والاستمرارية.
2. **اقرأ `templates/` واختر القالب المناسب** (شرح AI / مفهوم تقني / إعلان منتج).
3. **اقرأ `assets/brand.md`** والتزم بالألوان والخطوط.

## أثناء كتابة الفيديو (givemotion / HTML):
- لا تضع العناصر في مستوى مسطح. استخدم `perspective` و `transform: translateZ()` لخلق عمق.
- أضف `filter: blur()` خفيف للخلفيات، و `text-shadow` / `box-shadow` للنصوص والعناصر الرئيسية.
- الحركة: استخدم `cubic-bezier` مع ارتداد، أو أنماط spring. لا تستخدم `linear`.
- الانتقالات: استخدم تحول عنصر (morph) أو حركة كاميرا، وليس مجرد fade.
- أضف `film grain` عبر SVG أو CSS overlay خفيف (opacity 0.05-0.1).
- كل مشهد له "عنصر بطل" واحد، والباقي أصغر وأبعد.

## الصوت:
- شغّل `python3 scripts/get_music.py` أولاً.
- بعد `npx givemotion audio`، استخدم BPM لمحاذاة الانتقالات.
- أضف مؤثرات صوتية بسيطة إن أمكن (whoosh, click) عبر `ffmpeg` أو ملفات في `assets/sfx/`.

## الفحص:
- `npx givemotion check` — أصلح كل الأخطاء.
- `npx givemotion snapshot` — شاهد الإطارات. إذا بدت مسطحة أو "لقطات"، أعد كتابة المشهد بقواعد cinematic-craft.
- **لا تقبل فيديو يبدو كعرض شرائح.** إذا لزم الأمر، أعد التصميم.

## الرندر والدفع:
- `npx givemotion render -o out/video.mp4`
- ارفع إلى المستودع مع `SELECTION.md` يشرح كيف طبقت قواعد cinematic-craft.
