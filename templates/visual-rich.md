# قالب: فيديو غني بصريًا

## المبدأ
لا مشهد بدون 5 عناصر بصرية. الفيديو يجب أن "يُشاهد" لا "يُقرأ".

## بنية المشهد النموذجي (4 ثوانٍ)
| الطبقة | العنصر | الحركة | التوقيت |
|---|---|---|---|
| layer-back | grid.svg أو dots-grid.svg | fade-in بطيء + تحرك parallax | 0-4s |
| layer-back | blob-1.svg (لون ثانوي، opacity 0.2) | scale 0.8→1.1 | 0-4s |
| layer-mid | illustration (coffee-cup / monitor / person) | spring-in من الأسفل + rotate خفيف | 0.3-1s |
| layer-mid | shape (circle-outline) حول الرسم | stroke-dasharray draw 0.8s | 0.8-1.6s |
| layer-front | icon (sparkles / brain / zap) | slide-in من اليمين + scale bounce | 1-1.5s |
| layer-front | title (النص البطل) | text slam scale(3)→1 + blur | 1.5-2s |
| layer-front | subtitle (سطر صغير) | typewriter أو clip-path reveal | 2-2.5s |

## القواعد
- **لا يقل عن 5 عناصر** في كل مشهد.
- **حركة دخول مختلفة** لكل عنصر (لا تجعل كل العناصر تدخل بـ fade).
- **الرسم التوضيحي هو البطل**، النص يخدمه.
- **الأيقونة تشرح، لا تزين**: اختر أيقونة معنى المشهد (brain للذكاء، target للهدف، rocket للإطلاق).
- **الألوان**: 2-3 ألوان فقط. الأيقونات والأشكال تأخذ لون الهوية.

## الحركات الإلزامية (كل عنصر له واحدة)
- **scale + blur**: للعنوان (text slam)
- **spring bounce**: للرسم التوضيحي
- **rotate خفيف**: للأشكال
- **slide**: للأيقونات
- **stroke draw**: للخطوط والأشكال المحيطة
- **parallax**: للخلفية
- **pulse**: للأيقونة البطلة (تكرار خفيف)
