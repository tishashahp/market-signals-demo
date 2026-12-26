# Market intelligence agent, public demo

An agent that tracks the companies in a portfolio and the businesses around them.

I built it to answer one question. How do you know when something happens that could affect a company you own, even when that company isn't mentioned in the news?

It follows company filings, customers, suppliers, competitors, government announcements and private investments. It works out which developments matter to the portfolio, explains why, and puts what needs attention first. It also looks back at four years of filings and prices to see which signals mattered.

**[See the demo](https://tishashahp.github.io/market-signals-demo/)**

| 96 | 40,688 | 210 | 4 years |
|---|---|---|---|
| Stocks tracked | Company filings collected | Approved links between companies | Filings and prices |

The working agent is private and runs every day. This is a public demo of how it thinks, with a made-up portfolio.

## How it was built

**By hand before.** News was pieced together from chat groups and subscriptions, and trading levels were typed into Excel for every stock.

**What I automated.** Reading filings, suggesting links between companies, collecting outside news, loading prices, and checking what happened after each kind of news.

**What a person still decides.** Every link is approved before it is used. Claude suggested 885, each with the line it came from. 210 are approved, 314 bank links were reviewed and left out, and the rest are mostly weaker and not used. Fixed rules, not the AI, decide what is urgent.

**What changed along the way.** At first, any company named in a report counted as a connection, even a logo on a client page. That gave too many weak links. Now each link has a strength, and a name in a list never sends an alert on its own.

## How it works

1. Start with the portfolio.
2. Map the value chain, meaning customers, suppliers and competitors.
3. Add developments beyond listed companies, such as government decisions, import duties, private deals and world news. No sector is picked in advance.
4. Claude reads each filing and pulls out the facts. A number without the exact words behind it is dropped.
5. Fixed rules decide how urgent it is.
6. Two briefs a day, and at most five urgent alerts.
7. Prices and trading levels fill in on their own in a spreadsheet, beside what the agent knows.
8. Everything is kept, so it can test which signals mattered.

## How the signals are tested

- Each stock is measured against the market, 1, 5 and 20 trading days after the news.
- News after 3.30 pm, when the market has closed, counts from the next trading day.
- The result is set beside the same stocks on ordinary days.
- A pattern counts only with at least 20 cases across 8 or more stocks, when it is unlikely to be chance, points the same way in both halves of the period, holds against the sector too, and survives without big market days or any one stock.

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
