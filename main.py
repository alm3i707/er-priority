# ER PRIORITY - Emergency Priority Classification Simulator
# Fictional scenarios for educational use only

# code: (name, priority) - priority 1 is the most urgent, 5 the least
SCENARIOS = {
    "A": ("ACTIVE FIRE", 1), "B": ("CAR CRASH", 2),
    "C": ("GAS LEAK", 3), "D": ("MINOR INJURY", 4),
    "E": ("CARDIAC ARREST", 1), "F": ("BUILDING COLLAPSE", 1),
    "G": ("DROWNING", 1), "H": ("SEVERE BLEEDING", 1),
    "I": ("CHOKING", 1), "J": ("STROKE SYMPTOMS", 1),
    "K": ("ARMED ROBBERY", 2), "L": ("CHEMICAL SPILL", 2),
    "M": ("BROKEN BONE", 3), "N": ("ALLERGIC REACTION", 2),
    "O": ("POWER LINE DOWN", 3), "P": ("FLOODING", 3),
    "R": ("LOST CHILD", 2), "S": ("BURGLARY IN PROGRESS", 2),
    "T": ("EARTHQUAKE DAMAGE", 2), "U": ("HIGH FEVER", 3),
    "V": ("SPRAINED ANKLE", 4), "W": ("MINOR BURN", 4),
    "Y": ("NOISE COMPLAINT", 5), "Z": ("LOST PET", 5),
}


def classify_case(code):
    """Return the priority (1-5) of a scenario code, or None if the code is invalid."""
    if not isinstance(code, str) or code.strip().upper() not in SCENARIOS:
        return None
    return SCENARIOS[code.strip().upper()][1]


def add_case(cases, code):
    """Add the scenario to the cases list and return it, or None if the input is invalid."""
    priority = classify_case(code)
    if not isinstance(cases, list) or priority is None:
        return None
    case = {"name": "Scenario " + SCENARIOS[code.strip().upper()][0], "priority": priority}
    cases.append(case)
    return case


def save_cases(cases):
    """Save the cases to cases.txt as 'name,priority' lines; return True if saved."""
    if not isinstance(cases, list):
        return False
    with open("cases.txt", "w") as file:
        for case in cases:
            file.write(case["name"] + "," + str(case["priority"]) + "\n")
    return True


def run_tests():
    """Test every function with a normal, a boundary and a bad input."""
    # classify_case
    assert classify_case("A") == 1 and classify_case("D") == 4  # normal
    assert classify_case("a") == 1 and classify_case("Z") == 5  # boundary: lowercase, last code
    assert classify_case("X") is None and classify_case(5) is None  # bad input

    # add_case
    cases = []
    assert add_case(cases, "A")["priority"] == 1 and len(cases) == 1  # normal
    assert add_case(cases, "z")["priority"] == 5 and len(cases) == 2  # boundary: second case
    assert add_case(cases, "X") is None and add_case(None, "A") is None  # bad input
    assert len(cases) == 2

    # save_cases
    assert save_cases([{"name": "Test", "priority": 1}]) is True  # normal
    with open("cases.txt") as file:
        assert file.read() == "Test,1\n"
    assert save_cases([]) is True  # boundary: empty list gives an empty file
    with open("cases.txt") as file:
        assert file.read() == ""
    assert save_cases(None) is False  # bad input

    print("All tests passed!")


def main():
    """Ask for scenario codes until Q, then print the cases by priority and save them."""
    cases = []
    print("ER PRIORITY SYSTEM - educational simulation only")
    for code, (name, priority) in SCENARIOS.items():
        print(code, "- Scenario", name)
    print("Enter Q to finish.")

    running = True
    while running:
        code = input("Enter scenario code: ").strip().upper()
        if code == "Q":
            running = False
        elif add_case(cases, code) is None:
            print("Invalid input. Please try again.")
        else:
            print("Scenario added successfully! Priority:", cases[-1]["priority"])

    cases.sort(key=lambda case: case["priority"])
    print("\n===== FINAL CASE LIST =====")
    for case in cases:
        print(case["name"], "- Priority:", case["priority"])

    save_cases(cases)
    print("\nCases saved to cases.txt")


run_tests()
main()
