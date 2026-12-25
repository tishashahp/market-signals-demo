// The rules that decide how urgent a piece of news is. rules.py holds the same rules in Python,
// and test_rules.py checks that both give the same answer.
// Claude reads the filing and fills in the facts. It does not decide the urgency.
function decide(s) {
  let strength, direction, reason;
  if (s.type === "order") {
    const pct = s.value / s.revenue * 100;
    strength = pct >= 10 ? "high" : pct >= 3 ? "medium" : "low";
    direction = "positive";
    reason = "About " + (pct < 10 ? pct.toFixed(1) : Math.round(pct)) + "% of last year's revenue";
  } else if (s.type === "pledge") {
    const big = s.after > 50 || s.rise > 10;
    strength = big ? "high" : "medium";
    direction = "negative";
    reason = s.after > 50 ? "More than half of the promoter's shares are now pledged"
      : s.rise > 10 ? "Pledged shares rose by more than 10 points in one filing"
      : "Below the 50% line, and the rise is 10 points or less";
  } else if (s.type === "inspection") {
    if (s.outcome === "warning") { strength = "high"; direction = "negative"; reason = "An FDA warning letter is always urgent"; }
    else if (s.outcome === "observations") {
      strength = s.count > 5 ? "high" : "medium"; direction = "negative";
      reason = s.count > 5 ? "More than 5 observations" : "5 observations or fewer";
    } else { strength = "medium"; direction = "positive"; reason = "A closed inspection is good news, but not urgent"; }
  } else { strength = "low"; direction = "neutral"; reason = "Routine notice"; }
  const tier = s.type === "routine" ? "stored" : strength === "high" ? "urgent" : strength === "medium" ? "brief" : "also";
  return { strength, direction, reason, tier };
}
const CAP = 5; // never more than 5 urgent alerts a day, the rest wait for the brief
if (typeof module !== "undefined") module.exports = { decide, CAP };
