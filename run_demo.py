"""Runs the demo in the terminal. No API key, no installs.

    python3 run_demo.py              all three circles
    python3 run_demo.py --circles 1  only the companies in the portfolio
"""
import argparse
import json
from pathlib import Path

from rules import decide


def load():
    text = (Path(__file__).parent / "data.js").read_text(encoding="utf-8")
    return json.loads(text[text.index("const DATA = ") + 13:text.rindex("};") + 1])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--circles", default="1,2,3")
    on = {int(x) for x in ap.parse_args().circles.split(",")}
    data = load()
    companies = {c["id"]: c for c in data["companies"]}
    filings = {f["id"]: f for f in data["filings"]}
    where = {"urgent": "URGENT ALERT", "brief": "In the brief", "also": "One line under also filed", "stored": "Stored only"}

    print("\nWHAT THE RULES DECIDE")
    for f in data["filings"]:
        d = decide({**f, "revenue": companies[f["company"]]["revenue"]})
        print(f"  {companies[f['company']]['name']}, {f['headline']}\n    {where[d['tier']]}. {d['reason']}.")

    print("\nWHAT ARRIVES ON THE PHONE")
    missed = 0
    for m in data["messages"]:
        if m["circle"] not in on:
            missed += 1
            continue
        means = m["means"]
        if means == "@pct":
            f = filings[m["filing"]]
            means = decide({**f, "revenue": companies[f["company"]]["revenue"]})["reason"] + "."
        print(f"\n  {m['when']}{'  URGENT' if m['urgent'] else ''}  (circle {m['circle']})\n  {m['company']}\n  {m['text']}\n  What it means. {means}")
    print(f"\n{missed} of {len(data['messages'])} messages missed with these circles.\n")


if __name__ == "__main__":
    main()
