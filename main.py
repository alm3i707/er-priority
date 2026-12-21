# نظام أولويات الطوارئ - حالات وهمية للتعليم فقط. الكود: (الاسم، الأولوية) و 1 = الأخطر
SCENARIOS = {
    "A": ("حريق نشط", 1), "B": ("حادث سيارة", 2), "C": ("تسرب غاز", 3), "D": ("إصابة بسيطة", 4), "E": ("توقف قلب", 1),
    "F": ("انهيار مبنى", 1), "G": ("غرق", 1), "H": ("نزيف شديد", 1), "I": ("اختناق", 1), "J": ("أعراض جلطة", 1),
    "K": ("سطو مسلح", 2), "L": ("تسرب كيميائي", 2), "M": ("كسر عظم", 3), "N": ("حساسية شديدة", 2), "O": ("سلك كهرباء ساقط", 3),
    "P": ("فيضان", 3), "R": ("طفل مفقود", 2), "S": ("سرقة منزل", 2), "Y": ("شكوى إزعاج", 5), "Z": ("حيوان مفقود", 5)}

def classify_case(code):
    """ترجع أولوية الحالة (1-5) أو None إذا كان الكود غير صحيح."""
    code = str(code).strip().upper()
    return SCENARIOS[code][1] if code in SCENARIOS else None

def add_case(cases, code):
    """تضيف الحالة للقائمة وترجعها، أو ترجع None إذا كان المدخل غير صحيح."""
    priority = classify_case(code)
    if priority is None or not isinstance(cases, list):
        return None
    cases.append({"name": SCENARIOS[code.strip().upper()][0], "priority": priority})
    return cases[-1]

def save_cases(cases):
    """تحفظ الحالات في cases.txt بصيغة 'الاسم,الأولوية' وترجع True إذا تم الحفظ."""
    if not isinstance(cases, list):
        return False
    with open("cases.txt", "w", encoding="utf-8") as file:
        for case in cases:
            file.write(case["name"] + "," + str(case["priority"]) + "\n")
    return True

def run_tests():
    assert classify_case("A") == 1 and classify_case("D") == 4  # عادي
    assert classify_case("a") == 1 and classify_case("Z") == 5  # حدّي: حرف صغير وآخر كود
    assert classify_case("X") is None and classify_case(5) is None  # مدخل خاطئ
    cases = []
    assert add_case(cases, "A")["priority"] == 1  # عادي
    assert add_case(cases, "z")["priority"] == 5 and len(cases) == 2  # حدّي: حالة ثانية
    assert add_case(cases, "X") is None and add_case(None, "A") is None  # مدخل خاطئ
    assert save_cases(cases) is True and save_cases([]) is True and save_cases(None) is False
    print("All tests passed!")

def main():
    cases = []
    print("ER PRIORITY SYSTEM - اكتب Q للإنهاء")
    for code in SCENARIOS:  # عرض قائمة الحالات
        print(code, "-", SCENARIOS[code][0])
    code = input("Enter scenario code: ")
    while code.strip().upper() != "Q":  # نكرر حتى يكتب المستخدم Q
        if add_case(cases, code) is None:
            print("Invalid input. Please try again.")
        else:
            print("Scenario added successfully! Priority:", cases[-1]["priority"])
        code = input("Enter scenario code: ")
    print("===== FINAL CASE LIST =====")
    cases.sort(key=lambda case: case["priority"])  # الأخطر أولًا
    for case in cases:
        print(case["name"], "- Priority:", case["priority"])
    print("Cases saved to cases.txt" if save_cases(cases) else "Could not save the cases")

run_tests()
main()
