import json, sys
sys.path.insert(0, "src")
from er_logic import *

assert classify_case("A") == 1 and classify_case(" d ") == 4 and classify_case("y") == 5
for bad in ("Q", "X", "1", "AA", "", None, 5):
    assert classify_case(bad) is None
c = []; assert add_case(c, "A") is not None and len(c) == 1
assert add_case(None, "A") is None and add_case([], "X") is None
cases, inv = build_cases(["d", "A", "1", "c", "b"])
assert [k["priority"] for k in cases] == [1, 2, 3, 4] and inv == ["1"]
assert cases_to_text([]) == "" and cases_to_text(None) == ""
s, t, b = handle("POST", "/api/cases", "", b"codes=D,A,zz")
assert s == 200 and json.loads(b)["invalid"] == ["zz"] and json.loads(b)["cases"][0]["priority"] == 1
assert handle("POST", "/api/cases", "", b"\xff\xfe garbage")[0] == 200
assert handle("GET", "/api/cases", "codes=B,A")[0] == 200
assert handle("GET", "/cases.txt", "codes=B,A")[2] == "ACTIVE FIRE,1\nCAR CRASH,2\n"
assert handle("GET", "/")[0] == 200 and handle("GET", "/nope")[0] == 404 and handle("PUT", "/api/cases")[0] == 405
assert len(SCENARIOS) == 20 and "Q" not in SCENARIOS and "X" not in SCENARIOS
assert all(1 <= v["priority"] <= 5 for v in SCENARIOS.values())
page = handle("GET", "/")[2]
assert "__SCENARIOS__" not in page and "BUILDING COLLAPSE" in page and "ER Priority System" in page
print("All tests passed!")
