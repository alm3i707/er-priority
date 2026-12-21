# ER PRIORITY - fictional scenarios, educational use only. Code: (name, priority), 1 = most urgent
SCENARIOS = {
    "A": ("ACTIVE FIRE", 1), "B": ("CAR CRASH", 2), "C": ("GAS LEAK", 3), "D": ("MINOR INJURY", 4), "E": ("CARDIAC ARREST", 1),
    "F": ("BUILDING COLLAPSE", 1), "G": ("DROWNING", 1), "H": ("SEVERE BLEEDING", 1), "I": ("CHOKING", 1), "J": ("STROKE SYMPTOMS", 1),
    "K": ("ARMED ROBBERY", 2), "L": ("CHEMICAL SPILL", 2), "M": ("BROKEN BONE", 3), "N": ("ALLERGIC REACTION", 2), "O": ("POWER LINE DOWN", 3),
    "P": ("FLOODING", 3), "R": ("LOST CHILD", 2), "S": ("BURGLARY", 2), "Y": ("NOISE COMPLAINT", 5), "Z": ("LOST PET", 5)}

def classify_case(code):
    """Return the priority (1-5) of a scenario code, or None if it is invalid."""
    code = str(code).strip().upper()
    return SCENARIOS[code][1] if code in SCENARIOS else None

def add_case(cases, code):
    """Add a case to the list and return it, or None if the input is invalid."""
    priority = classify_case(code)
    if priority is None or not isinstance(cases, list):
        return None
    cases.append({"name": SCENARIOS[code.strip().upper()][0], "priority": priority})
    return cases[-1]

def save_cases(cases):
    """Save the cases to cases.txt as 'name,priority' lines; return True if saved."""
    if not isinstance(cases, list):
        return False
    with open("cases.txt", "w", encoding="utf-8") as file:
        for case in cases:
            file.write(case["name"] + "," + str(case["priority"]) + "\n")
    return True

def run_tests():
    assert classify_case("A") == 1 and classify_case("D") == 4  # normal
    assert classify_case("a") == 1 and classify_case("Z") == 5  # boundary: lowercase, last code
    assert classify_case("X") is None and classify_case(5) is None  # bad input
    cases = []
    assert add_case(cases, "A")["priority"] == 1  # normal
    assert add_case(cases, "z")["priority"] == 5 and len(cases) == 2  # boundary: second case
    assert add_case(cases, "X") is None and add_case(None, "A") is None  # bad input
    assert save_cases(cases) is True and save_cases([]) is True and save_cases(None) is False
    print("All tests passed!")

def main():
    cases = []
    print("ER PRIORITY SYSTEM - enter Q to finish")
    for code in SCENARIOS:  # show the list of scenarios
        print(code, "-", SCENARIOS[code][0])
    code = input("Enter scenario code: ")
    while code.strip().upper() != "Q":  # repeat until the user types Q
        if add_case(cases, code) is None:
            print("Invalid input. Please try again.")
        else:
            print("Scenario added successfully! Priority:", cases[-1]["priority"])
        code = input("Enter scenario code: ")
    print("===== FINAL CASE LIST =====")
    cases.sort(key=lambda case: case["priority"])  # most urgent first
    for case in cases:
        print(case["name"], "- Priority:", case["priority"])
    print("Cases saved to cases.txt" if save_cases(cases) else "Could not save the cases")

run_tests()
main()
