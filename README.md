# Power Pulse — Exercises Dataset

مستودع بيانات التمارين الرياضية لتطبيق Power Pulse.

## الملفات

| الملف | الوصف |
|-------|-------|
| `data/exercises_en.json` | الداتا الأصلية بالإنجليزية (1,324 تمرين) |
| `data/exercises_ar.json` | الداتا المترجمة للعربية *(يُضاف بعد الترجمة)* |
| `scripts/translate_exercises.py` | سكريبت الترجمة |

## الاستخدام في Flutter عبر jsDelivr CDN

```dart
// الداتا العربية
const String exercisesUrl =
  'https://cdn.jsdelivr.net/gh/YOUR_USERNAME/power-pulse-exercises@main/data/exercises_ar.json';
```

## هيكل كل تمرين

```json
{
  "id": "0001",
  "name_en": "3/4 sit-up",
  "name_ar": "جلسة جزئية",
  "category": "waist",
  "category_ar": "الخصر",
  "equipment": "body weight",
  "equipment_ar": "وزن الجسم",
  "target": "abs",
  "target_ar": "عضلات البطن",
  "instructions": {
    "en": "...",
    "ar": "..."
  },
  "instruction_steps": {
    "en": ["..."],
    "ar": ["..."]
  },
  "image": "images/0001-2gPfomN.jpg",
  "gif_url": "videos/0001-2gPfomN.gif"
}
```

## تشغيل الترجمة

```bash
cd scripts
pip install anthropic  # مش محتاج، بيستخدم urllib المدمج
export ANTHROPIC_API_KEY="your_key_here"
python translate_exercises.py
```

الـ script بيحفظ كل 10 تمارين، لو وقفت تقدر تكمل من نفس النقطة.

## المصدر

الداتا الأصلية من [hasaneyldrm/exercises-dataset](https://github.com/hasaneyldrm/exercises-dataset) — MIT License.  
الصور والـ GIFs © Gym Visual.
