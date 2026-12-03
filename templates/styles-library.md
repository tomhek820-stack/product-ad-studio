# مكتبة أنماط الموشن جرافيك

كل نمط له: تعريف، متى يُستخدم، تقنياته، ومرجعه في givemotion.

## أ) أنماط نصية (Text-Based)
| النمط | التقنيات | المرجع |
|---|---|---|
| Kinetic Typography | text slam, RGB split, motion blur | techniques/kinetic-type.md |
| Typewriter | حرف حرف، cursor وميض | techniques/text-reveals.md |
| Slab/Block text | نصوص كبيرة مقصوصة بـ clip-path | techniques/kinetic-type.md |
| Word morph | كلمة تتحول إلى كلمة (SVG path) | techniques/text-reveals.md |

## ب) أنماط 2D / مرسومة
| النمط | التقنيات | المرجع |
|---|---|---|
| Flat 2D | أشكال مسطحة، بدون ظل، ألوان صلبة | genres/explainer.md |
| Whiteboard | خطوط ترسم نفسها stroke-dasharray | techniques/hand-drawn.md |
| Hand-drawn | اهتزاز خفيف، خشونة | techniques/hand-drawn.md |
| Paper Cut | طبقات ورقية، ظلال صلبة | techniques/shapes-and-motion-graphics.md |

## ج) بيانات وإنفوجرافيك
| النمط | التقنيات | المرجع |
|---|---|---|
| Charts | أعمدة تنمو، أرقام تعد | techniques/numbers-and-charts.md |
| Isometric | منظور 30°، شبكة | techniques/diagrams.md |
| Diagrams | أسهم، عقد، اتصالات | techniques/diagrams.md |
| Data morph | رقم يتحول إلى رسم | techniques/numbers-and-charts.md |

## د) ثلاثي الأبعاد وعمق
| النمط | التقنيات | المرجع |
|---|---|---|
| 3D Extrusion | translateZ متعدد الطبقات، text-shadow متسلسل | cinematic-craft.md |
| Chrome/Liquid metal | تدرجات معدنية، انعكاسات | techniques/light-and-depth.md |
| Parallax depth | طبقات بسرعات مختلفة | cinematic-craft.md |
| Camera 3D | rotationY/X، perspective | techniques/camera-moves.md |

## هـ) مؤثرات بصرية
| النمط | التقنيات | المرجع |
|---|---|---|
| Particles | جزيئات Canvas، حركة فيزيائية | techniques/backgrounds-and-ambient.md |
| Glitch/VHS | RGB split، scanlines، noise | techniques/impacts-and-energy.md |
| Neon/Cyberpunk | توهج قوي، ألوان مشبعة | techniques/light-and-depth.md |
| Liquid/Smoke | SVG turbulence، morphing | techniques/backgrounds-and-ambient.md |
| Light sweep | موجة ضوء تعبر الشاشة | cinematic-craft.md |

## و) أنماط جمالية
| النمط | التقنيات | المرجع |
|---|---|---|
| Swiss Minimal | شبكة صارمة، فراغ، خط sans | styles.md |
| Brutalist | خطوط ضخمة، تباين عالٍ، بلا زخرفة | styles.md |
| Vaporwave | وردي/سماوي، شبكة أفقية، شمس | styles.md |
| Retro 70s | برتقالي/بني، خطوط منحنية | styles.md |

## ز) كائنات وشخصيات
| النمط | التقنيات | المرجع |
|---|---|---|
| Character rig | limbs منفصلة، keyframes | techniques/camera-moves.md |
| Product motion | دوران، scale، spotlight | genres/promo.md |
| Logo sting | reveal, morph, glow | techniques/logo-reveal.md |

## ح) انتقالات (تُستخدم بين أي نمطين)
| النمط | التقنيات |
|---|---|
| Morph | عنصر يتحول إلى عنصر (SVG path) |
| Wipe | clip-path من حافة |
| Camera pan | الكاميرا تتحرك، المشهد يتغير |
| Match cut | شكل في مشهد = شكل في التالي |
| Light flash | وميض ضوء يغطي القطع |
| Shape bridge | شكل يعبر من مشهد لمشهد |
