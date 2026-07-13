import json
import urllib.request
import time
import os

# ============================================================
# قاموس ثابت للقيم المتكررة (مش محتاجين API عليها)
# ============================================================

CATEGORIES_AR = {
    "waist": "الخصر",
    "upper legs": "الفخذين",
    "back": "الظهر",
    "lower legs": "أسفل الساقين",
    "chest": "الصدر",
    "upper arms": "الذراعين العلويين",
    "cardio": "كارديو",
    "shoulders": "الأكتاف",
    "lower arms": "الساعدين",
    "neck": "الرقبة",
}

EQUIPMENT_AR = {
    "body weight": "وزن الجسم",
    "dumbbell": "دمبل",
    "barbell": "بار",
    "cable": "كابل",
    "leverage machine": "ماكينة ضغط",
    "band": "إليستيك",
    "smith machine": "سميث ماشين",
    "kettlebell": "كيتل بيل",
    "weighted": "أوزان",
    "stability ball": "كرة توازن",
    "ez barbell": "بار EZ",
    "assisted": "مساعدة",
    "bosu ball": "كرة بوسو",
    "medicine ball": "كرة طبية",
    "resistance band": "مطاطة مقاومة",
    "roller": "رولر",
    "rope": "حبل",
    "skierg machine": "سكي إرج",
    "sled machine": "سليد",
    "olympic barbell": "بار أولمبي",
    "stationary bike": "دراجة ثابتة",
    "stepmill machine": "ستيب ميل",
    "tire": "إطار",
    "trap bar": "تراب بار",
    "upper body ergometer": "إرغوميتر الجزء العلوي",
    "wheel roller": "عجلة تمرين",
    "elliptical machine": "إليبتيكال",
    "hammer": "هامر",
}

TARGETS_AR = {
    "abs": "عضلات البطن",
    "quads": "عضلة الرباعية",
    "glutes": "عضلة الأرداف",
    "hamstrings": "عضلة الجزء الخلفي من الفخذ",
    "lats": "عضلة العريضة",
    "pectorals": "عضلة الصدر",
    "biceps": "عضلة البايسبس",
    "triceps": "عضلة الترايسبس",
    "delts": "عضلة الكتف",
    "calves": "عضلة الساق",
    "forearms": "عضلة الساعد",
    "upper back": "الظهر العلوي",
    "traps": "عضلة الشبشب",
    "adductors": "عضلة المقربة",
    "abductors": "عضلة المبعدة",
    "cardiovascular system": "الجهاز القلبي الوعائي",
    "spine": "العمود الفقري",
    "serratus anterior": "عضلة المنشار الأمامي",
    "levator scapulae": "عضلة رافعة لوح الكتف",
}

MUSCLE_GROUPS_AR = {
    "abdominals": "عضلات البطن",
    "ankle stabilizers": "مثبتات الكاحل",
    "ankles": "الكاحلين",
    "biceps": "البايسبس",
    "calves": "عضلة الساق",
    "chest": "الصدر",
    "core": "عضلات الكور",
    "deltoids": "عضلة الدلتا",
    "forearms": "الساعد",
    "glutes": "الأرداف",
    "hamstrings": "الجزء الخلفي من الفخذ",
    "hands": "اليدين",
    "hip flexors": "عضلات الورك",
    "latissimus dorsi": "العضلة العريضة",
    "lats": "العريضة",
    "lower back": "أسفل الظهر",
    "obliques": "العضلة المائلة",
    "quadriceps": "الرباعية",
    "rhomboids": "عضلة المعيني",
    "rotator cuff": "عضلة الكفة الدوارة",
    "shoulders": "الأكتاف",
    "soleus": "عضلة النعلية",
    "trapezius": "عضلة الشبشب",
    "traps": "الشبشب",
    "triceps": "الترايسبس",
    "upper back": "الظهر العلوي",
    "wrist extensors": "باسطات الرسغ",
    "wrist flexors": "قابضات الرسغ",
    "wrists": "الرسغين",
}

# ============================================================
# دالة ترجمة الـ instructions عن طريق Claude API
# ============================================================

def translate_instructions(text_en, exercise_name):
    """ترجمة تعليمات التمرين للعربي"""
    prompt = f"""أنت مترجم متخصص في اللياقة البدنية. ترجم تعليمات تمرين "{exercise_name}" التالية للعربية المصرية البسيطة والواضحة.

التعليمات بالإنجليزية:
{text_en}

قواعد مهمة:
- اكتب بالعربية الفصحى البسيطة المفهومة
- حافظ على المصطلحات الرياضية الصحيحة
- الرد يكون التعليمات المترجمة فقط بدون أي كلام إضافي"""

    payload = json.dumps({
        "model": "claude-sonnet-4-6",
        "max_tokens": 1000,
        "messages": [{"role": "user", "content": prompt}]
    }).encode("utf-8")

    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages",
        data=payload,
        headers={
            "Content-Type": "application/json",
            "anthropic-version": "2023-06-01",
        },
        method="POST"
    )

    with urllib.request.urlopen(req, timeout=30) as resp:
        result = json.loads(resp.read())
        return result["content"][0]["text"].strip()


def translate_steps(steps_en, exercise_name):
    """ترجمة خطوات التمرين للعربي"""
    steps_text = "\n".join(f"{i+1}. {s}" for i, s in enumerate(steps_en))
    prompt = f"""ترجم خطوات تمرين "{exercise_name}" للعربية البسيطة. أعد كل خطوة في سطر منفصل مرقم.

{steps_text}

الرد يكون الخطوات المترجمة فقط بنفس الترقيم."""

    payload = json.dumps({
        "model": "claude-sonnet-4-6",
        "max_tokens": 1000,
        "messages": [{"role": "user", "content": prompt}]
    }).encode("utf-8")

    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages",
        data=payload,
        headers={
            "Content-Type": "application/json",
            "anthropic-version": "2023-06-01",
        },
        method="POST"
    )

    with urllib.request.urlopen(req, timeout=30) as resp:
        result = json.loads(resp.read())
        raw = result["content"][0]["text"].strip()
        lines = [l.strip() for l in raw.split("\n") if l.strip()]
        steps = []
        for line in lines:
            # شيل الترقيم من أول السطر
            for i in range(1, 20):
                if line.startswith(f"{i}.") or line.startswith(f"{i})"):
                    line = line[len(str(i))+1:].strip()
                    break
            if line:
                steps.append(line)
        return steps


def translate_name(name_en):
    """ترجمة اسم التمرين للعربي"""
    prompt = f"""ترجم اسم التمرين التالي للعربية بشكل مختصر ومفهوم. الرد يكون الاسم المترجم فقط.

التمرين: {name_en}

مثال: "Barbell Bench Press" → "بنش برس بالبار"
مثال: "Dumbbell Bicep Curl" → "كيرل بايسبس بالدمبل" """

    payload = json.dumps({
        "model": "claude-sonnet-4-6",
        "max_tokens": 100,
        "messages": [{"role": "user", "content": prompt}]
    }).encode("utf-8")

    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages",
        data=payload,
        headers={
            "Content-Type": "application/json",
            "anthropic-version": "2023-06-01",
        },
        method="POST"
    )

    with urllib.request.urlopen(req, timeout=30) as resp:
        result = json.loads(resp.read())
        return result["content"][0]["text"].strip()


# ============================================================
# Main: ترجمة الداتا كلها
# ============================================================

def main():
    print("تحميل الداتا...")
    with open("exercises_en.json", "r", encoding="utf-8") as f:
        exercises = json.load(f)

    # لو فيه progress محفوظ، كمّل منه
    output_file = "exercises_ar.json"
    if os.path.exists(output_file):
        with open(output_file, "r", encoding="utf-8") as f:
            translated = json.load(f)
        done_ids = {e["id"] for e in translated}
        print(f"كمّلنا من آخر نقطة: {len(translated)} تمرين مترجم")
    else:
        translated = []
        done_ids = set()

    total = len(exercises)
    errors = []

    for i, ex in enumerate(exercises):
        if ex["id"] in done_ids:
            continue

        print(f"[{i+1}/{total}] {ex['name']}...", end=" ", flush=True)

        try:
            # ترجمة الاسم
            name_ar = translate_name(ex["name"])
            time.sleep(0.3)

            # ترجمة الـ instructions
            instructions_ar = translate_instructions(
                ex["instructions"]["en"], ex["name"]
            )
            time.sleep(0.3)

            # ترجمة الـ steps
            steps_ar = translate_steps(
                ex["instruction_steps"]["en"], ex["name"]
            )
            time.sleep(0.3)

            # بناء الـ object المترجم
            translated_ex = {
                "id": ex["id"],
                "name_en": ex["name"],
                "name_ar": name_ar,
                "category": ex["category"],
                "category_ar": CATEGORIES_AR.get(ex["category"], ex["category"]),
                "body_part": ex["body_part"],
                "body_part_ar": CATEGORIES_AR.get(ex["body_part"], ex["body_part"]),
                "equipment": ex["equipment"],
                "equipment_ar": EQUIPMENT_AR.get(ex["equipment"], ex["equipment"]),
                "target": ex["target"],
                "target_ar": TARGETS_AR.get(ex["target"], ex["target"]),
                "muscle_group": ex["muscle_group"],
                "muscle_group_ar": MUSCLE_GROUPS_AR.get(ex["muscle_group"], ex["muscle_group"]),
                "secondary_muscles": ex["secondary_muscles"],
                "secondary_muscles_ar": [
                    MUSCLE_GROUPS_AR.get(m, m) for m in ex["secondary_muscles"]
                ],
                "instructions": {
                    "en": ex["instructions"]["en"],
                    "ar": instructions_ar,
                },
                "instruction_steps": {
                    "en": ex["instruction_steps"]["en"],
                    "ar": steps_ar,
                },
                "image": ex["image"],
                "gif_url": ex["gif_url"],
                "media_id": ex.get("media_id", ""),
            }

            translated.append(translated_ex)
            print(f"✓ {name_ar}")

            # احفظ كل 10 تمارين عشان متخسرش progress
            if len(translated) % 10 == 0:
                with open(output_file, "w", encoding="utf-8") as f:
                    json.dump(translated, f, ensure_ascii=False, indent=2)
                print(f"  → حفظنا {len(translated)} تمرين")

        except Exception as e:
            print(f"✗ خطأ: {e}")
            errors.append({"id": ex["id"], "name": ex["name"], "error": str(e)})
            time.sleep(1)

    # حفظ نهائي
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(translated, f, ensure_ascii=False, indent=2)

    print(f"\n✅ خلصنا! {len(translated)} تمرين مترجم")
    if errors:
        print(f"⚠ أخطاء: {len(errors)} تمرين")
        with open("translation_errors.json", "w", encoding="utf-8") as f:
            json.dump(errors, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
