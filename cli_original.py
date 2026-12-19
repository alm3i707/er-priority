# ER PRIORITY
# Emergency Priority Classification Simulator

# Fictional scenarios for educational use only

SCENARIOS = {
    "A": {"name": "Scenario ACTIVE FIRE", "priority": 1},
    "B": {"name": "Scenario CAR CRASH", "priority": 2},
    "C": {"name": "Scenario GAS LEAK", "priority": 3},
    "D": {"name": "Scenario MINOR INJURY", "priority": 4}
}


def classify_case(code):
    """Classify a fictional scenario using its assigned code."""

    if not isinstance(code, str) or code.upper() not in SCENARIOS:
        raise ValueError("Invalid scenario code.")

    code = code.upper()

    if code == "A":
        return 1
    elif code == "B":
        return 2
    elif code == "C":
        return 3
    else:
        return 4


def add_case(cases, code):
    """Add a fictional scenario to the cases list."""

    if not isinstance(cases, list):
        raise TypeError("Cases must be a list.")

    priority = classify_case(code)

    case = {
        "name": SCENARIOS[code.upper()]["name"],
        "priority": priority
    }

    cases.append(case)
    return case


def save_cases(cases):
    """Save all fictional cases to a text file."""

    if not isinstance(cases, list):
        raise TypeError("Cases must be a list.")

    with open("cases.txt", "w") as file:
        for case in cases:
            file.write(
                case["name"] + "," +
                str(case["priority"]) + "\n"
            )


# Function tests using assert

def run_tests():

    # Tests for classify_case()
    assert classify_case("A") == 1
    assert classify_case("D") == 4

    try:
        classify_case("X")
        assert False
    except ValueError:
        assert True

    # Tests for add_case()
    test_cases = []
    add_case(test_cases, "A")
    assert len(test_cases) == 1

    empty_cases = []
    add_case(empty_cases, "D")
    assert empty_cases[0]["priority"] == 4

    try:
        add_case([], "X")
        assert False
    except ValueError:
        assert True

    # Tests for save_cases()
    save_cases([{"name": "Test", "priority": 1}])

    save_cases([])
    assert True

    try:
        save_cases(None)
        assert False
    except TypeError:
        assert True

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
    print("Enter Q to finish.")
    print("--------------------------------")

    while True:

        code = input("Enter scenario code: ").strip().upper()

        if code == "Q":
            break

        try:
            case = add_case(cases, code)
            print("Scenario added successfully!")
            print("Priority:", case["priority"])

        except (ValueError, TypeError):
            print("Invalid input. Please try again.")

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
