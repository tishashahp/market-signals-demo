"""The rules that decide how urgent a piece of news is. Same rules as rules.js.

Claude reads the filing and fills in the facts. It does not decide the urgency.
"""
import math

CAP = 5  # never more than 5 urgent alerts a day, the rest wait for the brief


def decide(s):
    kind = s["type"]
    if kind == "order":
        pct = s["value"] / s["revenue"] * 100
        strength = "high" if pct >= 10 else "medium" if pct >= 3 else "low"
        direction = "positive"
        shown = f"{pct:.1f}" if pct < 10 else str(math.floor(pct + 0.5))
        reason = f"About {shown}% of last year's revenue"
    elif kind == "pledge":
        strength = "high" if s["after"] > 50 or s["rise"] > 10 else "medium"
        direction = "negative"
        reason = ("More than half of the promoter's shares are now pledged" if s["after"] > 50
                  else "Pledged shares rose by more than 10 points in one filing" if s["rise"] > 10
                  else "Below the 50% line, and the rise is 10 points or less")
    elif kind == "inspection":
        if s["outcome"] == "warning":
            strength, direction, reason = "high", "negative", "An FDA warning letter is always urgent"
        elif s["outcome"] == "observations":
            many = s["count"] > 5
            strength, direction = ("high" if many else "medium"), "negative"
            reason = "More than 5 observations" if many else "5 observations or fewer"
        else:
            strength, direction, reason = "medium", "positive", "A closed inspection is good news, but not urgent"
    else:
        strength, direction, reason = "low", "neutral", "Routine notice"
    tier = "stored" if kind == "routine" else {"high": "urgent", "medium": "brief", "low": "also"}[strength]
    return {"strength": strength, "direction": direction, "reason": reason, "tier": tier}
