# قالب: ضربة (Impact / Drop)

## المدة والبنية (10-15 ثانية، عمودي 9:16)
- **0-2s**: صمت بصري — خلفية داكنة، شعار صغير، همسة موسيقية
- **2-2.3s**: **الضربة الأولى** — نص عريض يقصف الشاشة (scale 3x → 1x + blur 20px → 0 + screen shake)
- **2.3-5s**: عنوان ثانٍ يدخل بـ slide حاد من اليمين + RGB split خفيف
- **5-8s**: 3 كلمات مفتاحية، كل واحدة **ضربة منفصلة** على beat
- **8-11s**: الرقم/الإحصائية الضخمة تنكشف بـ clip-path من المركز + flash أبيض 2 إطار
- **11-14s**: الـ CTA يهبط من الأعلى بـ impact + ارتداد
- **14-15s**: خاتمة ساكنة — شعار + سطر واحد

## التقنيات الإلزامية
- **Impact frames**: عند كل ضربة، أضف إطارين أبيض كامل (`background: white`) ثم عودة فورية للخلفية الداكنة
- **Screen shake**: `@keyframes shake { 0%,100%{transform:translate(0,0)} 25%{transform:translate(-8px,4px)} 50%{transform:translate(6px,-3px)} 75%{transform:translate(-4px,2px)} }` بمدة 200ms
- **Text slam**: `scale(3)` + `blur(20px)` + `opacity:0` → `scale(1)` + `blur(0)` + `opacity:1` في 250ms بـ `cubic-bezier(.2,1.4,.4,1)`
- **RGB split**: `text-shadow: -3px 0 red, 3px 0 cyan` يظهر لـ 100ms عند الضربة
- **Flash**: عنصر `div.flash` أبيض كامل الشاشة، opacity 1 → 0 في 100ms
- **Zoom punch**: على كل ضربة، `body` يتسع 1 → 1.08 ثم يعود في 300ms
- **Motion blur**: عند الحركات السريعة، فلتر blur أفقي 8px يتلاشى
- **Parallax سريع**: 3 طبقات تتحرك بسرعات مختلفة عند كل ضربة

## الأسلوب البصري
- خلفية سوداء نقية `#000` أو داكنة جدًا
- نص أبيض عريض (font-weight 900)، حجم 200px+، يملأ العرض
- لون تأكيد واحد فقط (أحمر `#ff2d2d` أو أصفر `#ffd60a`)
- لا ظلال ناعمة — ظلال حادة أو لا شيء
- حبيبات فيلم كثيفة (opacity 0.15)

## الصوت
- موسيقى energetic (bass-heavy). شغّل `python3 scripts/get_music.py energetic`
- كل ضربة نصية يجب أن تتزامن مع ضربة إيقاعية (BPM من `data-bpm`)
- أضف SFX: `assets/sfx/click.mp3` عند كل ضربة، `assets/sfx/whoosh.mp3` عند الانتقالات
- الصمت قبل أول ضربة جزء من التصميم

## المرجع في givemotion
- references/techniques/impacts-and-energy.md
- references/techniques/kinetic-type.md
- references/techniques/scene-transitions.md
