"""ER Priority - core logic (educational simulation, fictional scenarios)."""
import json
from urllib.parse import parse_qs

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
    "Q": {"name": "Scenario LOST CHILD", "priority": 2},
    "R": {"name": "Scenario BURGLARY IN PROGRESS", "priority": 2},
    "S": {"name": "Scenario EARTHQUAKE DAMAGE", "priority": 2},
    "T": {"name": "Scenario HIGH FEVER", "priority": 3},
    "U": {"name": "Scenario SPRAINED ANKLE", "priority": 4},
    "V": {"name": "Scenario MINOR BURN", "priority": 4},
    "W": {"name": "Scenario NOISE COMPLAINT", "priority": 5},
    "X": {"name": "Scenario LOST PET", "priority": 5},
    "Y": {"name": "Scenario STUCK ELEVATOR", "priority": 4},
    "Z": {"name": "Scenario FALLEN TREE", "priority": 4},
}


def classify_case(code):
    if not isinstance(code, str) or code.strip().upper() not in SCENARIOS:
        raise ValueError("Invalid scenario code.")
    return SCENARIOS[code.strip().upper()]["priority"]


def add_case(cases, code):
    if not isinstance(cases, list):
        raise TypeError("Cases must be a list.")
    priority = classify_case(code)
    case = {"name": SCENARIOS[code.strip().upper()]["name"], "priority": priority}
    cases.append(case)
    return case


def build_cases(codes):
    """Return (sorted_cases, invalid_codes) for a list of codes."""
    cases, invalid = [], []
    for code in codes:
        try:
            add_case(cases, code)
        except (ValueError, TypeError):
            invalid.append(code)
    cases.sort(key=lambda c: c["priority"])
    return cases, invalid


def cases_to_text(cases):
    if not isinstance(cases, list):
        raise TypeError("Cases must be a list.")
    return "".join(f'{c["name"]},{c["priority"]}\n' for c in cases)


PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ER Priority System</title>
<style>
body{font-family:system-ui,sans-serif;max-width:560px;margin:2rem auto;padding:0 1rem;color:#1b1b1b}
h1{font-size:1.4rem}.note{color:#666;font-size:.9rem}
button{padding:.6rem .9rem;margin:.25rem;border:1px solid #bbb;border-radius:8px;background:#f6f6f6;cursor:pointer;font-size:1rem}
button.go{background:#1b1b1b;color:#fff}li{margin:.3rem 0}.p1{color:#b00020}.p2{color:#c25b00}.p3{color:#8a7500}.p4{color:#2e7d32}.p5{color:#555}button{font-size:.85rem}
</style></head><body>
<h1>ER Priority System</h1>
<p class="note">Educational simulation only. Fictional scenarios.</p>
<div id="btns"></div>
<p>Selected: <b id="sel">none</b></p>
<button class="go" id="go">Classify</button> <button id="clr">Clear</button>
<ol id="out"></ol>
<p><a id="dl" href="#" hidden>Download cases.txt</a></p>
<script>
const S=__SCENARIOS__;
let picked=[];const $=id=>document.getElementById(id);
for(const k in S){const b=document.createElement("button");b.textContent=k+" - "+S[k].replace("Scenario ","");
b.onclick=()=>{picked.push(k);$("sel").textContent=picked.join(", ")};$("btns").append(b)}
$("clr").onclick=()=>{picked=[];$("sel").textContent="none";$("out").innerHTML="";$("dl").hidden=true};
$("go").onclick=async()=>{
 const r=await fetch("/api/cases",{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify({codes:picked})});
 const d=await r.json();$("out").innerHTML="";
 d.cases.forEach(c=>{const li=document.createElement("li");li.className="p"+c.priority;
  li.textContent=c.name+" - Priority: "+c.priority;$("out").append(li)});
 $("dl").href="/cases.txt?codes="+encodeURIComponent(picked.join(","));$("dl").hidden=!d.cases.length};
</script></body></html>"""


def handle(method, path, query="", body=b""):
    """Pure request handler -> (status, content_type, body_str)."""
    j = lambda status, obj: (status, "application/json", json.dumps(obj))
    if path == "/" and method == "GET":
        names = {k: v["name"] for k, v in SCENARIOS.items()}
        return 200, "text/html; charset=utf-8", PAGE.replace("__SCENARIOS__", json.dumps(names))
    if path == "/health" and method == "GET":
        return j(200, {"ok": True})
    if path == "/api/cases":
        if method == "GET":
            codes = [c for c in parse_qs(query).get("codes", [""])[0].split(",") if c.strip()]
        elif method == "POST":
            try:
                codes = json.loads(body or b"{}").get("codes", [])
                if not isinstance(codes, list) or len(codes) > 1000:
                    raise ValueError
            except (ValueError, AttributeError):
                return j(400, {"error": 'Body must be JSON like {"codes": ["A","D"]}'})
        else:
            return j(405, {"error": "Method not allowed"})
        cases, invalid = build_cases(codes)
        return j(200, {"cases": cases, "invalid": invalid})
    if path == "/cases.txt" and method == "GET":
        codes = [c for c in parse_qs(query).get("codes", [""])[0].split(",") if c.strip()]
        return 200, "text/plain; charset=utf-8", cases_to_text(build_cases(codes)[0])
    return j(404, {"error": "Not found"})
