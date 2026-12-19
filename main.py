# ER PRIORITY
# Emergency Priority Classification Simulator

# Fictional scenarios for educational use only

SCENARIOS = {
    "A": {"name": "Scenario ACTIVE FIRE", "priority": 1},
    "B": {"name": "Scenario CAR CRASH", "priority": 2},
    "C": {"name": "Scenario GAS LEAK", "priority": 3},
    "D": {"name": "Scenario MINOR INJURY", "priority": 4},
    "E": {"name": "Scenario CARDIAC ARREST", "priority": 1},
    "F": {"name": "Scenario BUILDING COLLAPSE", "priority": 1},
    "G": {"name": "Scenario DROWNING", "priority": 1},
    "H": {"name": "Scenario SEVERE BLEEDING", "priority": 1},
    "I": {"name": "Scenario CHOKING", "priority": 1},
    "J": {"name": "Scenario STROKE SYMPTOMS", "priority": 1},
    "K": {"name": "Scenario ARMED ROBBERY", "priority": 2},
    "L": {"name": "Scenario CHEMICAL SPILL", "priority": 2},
    "M": {"name": "Scenario BROKEN BONE", "priority": 3},
    "N": {"name": "Scenario ALLERGIC REACTION", "priority": 2},
    "O": {"name": "Scenario POWER LINE DOWN", "priority": 3},
    "P": {"name": "Scenario FLOODING", "priority": 3},
    "R": {"name": "Scenario LOST CHILD", "priority": 2},
    "S": {"name": "Scenario BURGLARY IN PROGRESS", "priority": 2},
    "T": {"name": "Scenario EARTHQUAKE DAMAGE", "priority": 2},
    "U": {"name": "Scenario HIGH FEVER", "priority": 3},
    "V": {"name": "Scenario SPRAINED ANKLE", "priority": 4},
    "W": {"name": "Scenario MINOR BURN", "priority": 4},
    "Y": {"name": "Scenario NOISE COMPLAINT", "priority": 5},
    "Z": {"name": "Scenario LOST PET", "priority": 5}
}


def classify_case(code):
    """Classify a fictional scenario using its assigned code."""

    if not isinstance(code, str) or code.upper() not in SCENARIOS:
        return None

    code = code.upper()

    if code in ("A", "E", "F", "G", "H", "I", "J"):
        return 1
    elif code in ("B", "K", "L", "N", "R", "S", "T"):
        return 2
    elif code in ("C", "M", "O", "P", "U"):
        return 3
    elif code in ("Y", "Z"):
        return 5
    else:
        return 4


def add_case(cases, code):
    """Add a fictional scenario to the cases list."""

    if not isinstance(cases, list):
        return None

    priority = classify_case(code)

    if priority is None:
        return None

    case = {
        "name": SCENARIOS[code.upper()]["name"],
        "priority": priority
    }

    cases.append(case)
    return case


def save_cases(cases):
    """Save all fictional cases to a text file."""

    if not isinstance(cases, list):
        return False

    with open("cases.txt", "w") as file:
        for case in cases:
            file.write(
                case["name"] + "," +
                str(case["priority"]) + "\n"
            )

    return True


# Function tests using assert

def run_tests():

    # Tests for classify_case()
    assert classify_case("A") == 1
    assert classify_case("D") == 4

    assert classify_case("X") is None

    # Tests for add_case()
    test_cases = []
    add_case(test_cases, "A")
    assert len(test_cases) == 1

    empty_cases = []
    add_case(empty_cases, "D")
    assert empty_cases[0]["priority"] == 4

    assert add_case([], "X") is None

    # Tests for save_cases()
    save_cases([{"name": "Test", "priority": 1}])

    save_cases([])
    assert True

    assert save_cases(None) is False

    print("All tests passed!")


# Main program

def main():

    cases = []

    print("================================")
    print("       ER PRIORITY SYSTEM")
    print("================================")
    print("Educational simulation only.")
    print("A - Scenario Alpha")
    print("B - Scenario Beta")
    print("C - Scenario Gamma")
    print("D - Scenario Delta")
    print("E - Scenario CARDIAC ARREST")
    print("F - Scenario BUILDING COLLAPSE")
    print("G - Scenario DROWNING")
    print("H - Scenario SEVERE BLEEDING")
    print("I - Scenario CHOKING")
    print("J - Scenario STROKE SYMPTOMS")
    print("K - Scenario ARMED ROBBERY")
    print("L - Scenario CHEMICAL SPILL")
    print("M - Scenario BROKEN BONE")
    print("N - Scenario ALLERGIC REACTION")
    print("O - Scenario POWER LINE DOWN")
    print("P - Scenario FLOODING")
    print("R - Scenario LOST CHILD")
    print("S - Scenario BURGLARY IN PROGRESS")
    print("T - Scenario EARTHQUAKE DAMAGE")
    print("U - Scenario HIGH FEVER")
    print("V - Scenario SPRAINED ANKLE")
    print("W - Scenario MINOR BURN")
    print("Y - Scenario NOISE COMPLAINT")
    print("Z - Scenario LOST PET")
    print("Enter Q to finish.")
    print("--------------------------------")

    running = True

    while running:

        code = input("Enter scenario code: ").strip().upper()

        if code == "Q":
            running = False
        else:
            case = add_case(cases, code)

            if case is None:
                print("Invalid input. Please try again.")
            else:
                print("Scenario added successfully!")
                print("Priority:", case["priority"])

    # Sort cases by priority
    cases.sort(key=lambda x: x["priority"])

    print("\n===== FINAL CASE LIST =====")

    for case in cases:
        print(case["name"], "- Priority:", case["priority"])

    save_cases(cases)

    print("\nCases saved to cases.txt")
    print("Program finished.")


# Run tests and program

run_tests()
main()
