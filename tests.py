import json, sys
sys.path.insert(0, "src")
from er_logic import *

assert classify_case("A") == 1 and classify_case(" d ") == 4
for bad in ("1", "AA", "", None, 5):
    try: classify_case(bad); assert False
    except ValueError: pass
c = []; add_case(c, "A"); assert len(c) == 1
try: add_case(None, "A"); assert False
except TypeError: pass
cases, inv = build_cases(["d", "A", "1", "c", "b"])
assert [k["priority"] for k in cases] == [1, 2, 3, 4] and inv == ["1"]
assert cases_to_text([]) == ""
s, t, b = handle("POST", "/api/cases", "", b'{"codes":["D","A","zz"]}')
assert s == 200 and json.loads(b)["invalid"] == ["zz"] and json.loads(b)["cases"][0]["priority"] == 1
assert handle("POST", "/api/cases", "", b"nope")[0] == 400
assert handle("POST", "/api/cases", "", b"[1]")[0] == 400
assert handle("GET", "/api/cases", "codes=B,A")[0] == 200
assert handle("GET", "/cases.txt", "codes=B,A")[2] == "Scenario ACTIVE FIRE,1\nScenario CAR CRASH,2\n"
assert handle("GET", "/")[0] == 200 and handle("GET", "/nope")[0] == 404 and handle("PUT", "/api/cases")[0] == 405
assert len(SCENARIOS) > 23 and set(SCENARIOS) == set("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
assert all(1 <= v["priority"] <= 5 for v in SCENARIOS.values())
assert len({v["name"] for v in SCENARIOS.values()}) == len(SCENARIOS)
assert classify_case("e") == 1 and classify_case("W") == 5
page = handle("GET", "/")[2]
assert "__SCENARIOS__" not in page and "BUILDING COLLAPSE" in page
print("All tests passed!")
