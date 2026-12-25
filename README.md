# Market signals agent, public demo

An agent that watches a stock portfolio, the companies connected to it, and the wider news. It works out what each piece of news means for the portfolio and sends only what matters.

The working agent is private and runs every day. This is a public demo of how it thinks, with a made-up portfolio.

## How it thinks

1. Start with what you own.
2. Add the companies around it, such as customers, suppliers and competitors. Every link needs a source, and a person approves it.
3. Add the wider town, such as government decisions, import duties, deals and world news. No sector is picked in advance.
4. Claude reads each filing and pulls out the facts. A number without the exact words behind it is dropped.
5. Fixed rules decide how urgent it is.
6. Two briefs a day, and at most five urgent alerts.
7. Prices and trading levels fill in on their own in a spreadsheet, beside what the agent knows.
8. Everything is kept, so it can check what the news did to the price.

## What is real

- The companies, filings, orders, news and prices, each with a link
- The urgency rules, which run live on the page and in Python
- The totals and patterns in the analysis, copied from the private agent

## What is sample

- The portfolio and the phone messages
- The spreadsheet formula, which stands in for a private one
- What Claude read in each filing, saved beforehand. The demo makes no live calls.

## Run it

Open `index.html` in a browser. For the terminal version you need Python 3 and nothing else.

    python3 run_demo.py
    python3 run_demo.py --circles 1
    python3 test_rules.py

| File | What it does |
|---|---|
| `index.html` | The page |
| `data.js` | Every fact in the demo, with its source |
| `rules.js`, `rules.py` | The urgency rules, once for the page and once for Python |
| `test_rules.py` | Checks the rules, and that both versions always agree |

## Known limits

- The patterns cover only the stocks the private agent follows today.
- Market index data for April 2024 to October 2025 is missing, so news from those months is not counted.
- This is not advice to buy or sell anything.

Built by Tisha Shah with Claude Code.
