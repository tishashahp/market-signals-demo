"""Checks the rules at their edges, and that the web page and Python always agree (needs node)."""
import json
import shutil
import subprocess
from pathlib import Path

from rules import decide
from run_demo import load

HERE = Path(__file__).parent


def order(pct):
    return {"type": "order", "value": pct, "revenue": 100}


EDGES = [(order(10), "urgent"), (order(9.99), "brief"), (order(3), "brief"), (order(2.99), "also"),
         ({"type": "pledge", "after": 50, "rise": 10}, "brief"), ({"type": "pledge", "after": 50.1, "rise": 0}, "urgent"),
         ({"type": "pledge", "after": 20, "rise": 10.1}, "urgent"), ({"type": "inspection", "outcome": "warning"}, "urgent"),
         ({"type": "inspection", "outcome": "observations", "count": 5}, "brief"),
         ({"type": "inspection", "outcome": "observations", "count": 6}, "urgent"),
         ({"type": "inspection", "outcome": "clean"}, "brief"), ({"type": "routine"}, "stored")]


def main():
    for s, want in EDGES:
        assert decide(s)["tier"] == want, (s, want, decide(s))
    data = load()
    rev = {c["id"]: c["revenue"] for c in data["companies"]}
    by_id = {f["id"]: f for f in data["filings"]}
    for m in data["messages"]:  # the phone must say what the rules say
        if m.get("filing"):
            f = by_id[m["filing"]]
            assert (decide({**f, "revenue": rev[f["company"]]})["tier"] == "urgent") == m["urgent"], m
    cases = [s for s, _ in EDGES] + [{"type": "order", "value": v, "revenue": 2153.69} for v in range(1, 700, 7)]
    cases += [{"type": "pledge", "after": a, "rise": r} for a in range(0, 101, 10) for r in range(0, 31, 5)]
    if shutil.which("node"):
        js = "const {decide}=require('./rules.js');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(decide)))"
        out = json.loads(subprocess.run(["node", "-e", js, json.dumps(cases)], cwd=HERE, capture_output=True, text=True, check=True).stdout)
        for s, o in zip(cases, out):
            assert o == decide(s), (s, o, decide(s))
        print(f"{len(cases)} cases give the same answer in the page and in Python")
    print(f"{len(EDGES)} edge cases pass")


if __name__ == "__main__":
    main()
