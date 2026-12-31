# Research Budget Planner

Greedy value-density knapsack for research tasks under token and time budgets, with reserve and approval threshold.

Part of Prat's research/data agent series (batch A4, 2026-12-30). Mock LLM/corpus
by default: everything runs offline with the Python standard library only.
Outward actions (alerts, publishing) are approval-gated where present, and
every run emits an `audit` trail in its output.

## Run

```bash
python3 main.py --demo
python3 -m unittest discover -s tests -v
```

## Sample output (real run, 2026-12-30)

```
{
  "chosen": [
    "fact check claims",
    "write report",
    "literature scan"
  ],
  "skipped": [
    "competitor sweep",
    "deep dive datasheets"
  ],
  "tokens_used": 4200,
  "minutes_used": 70,
  "value": 21,
  "needs_approval": false,
  "audit": [
    "10% token reserve held",
    "greedy by value density"
  ]
}
```

## Files

- `research_budget_planner.py` — core logic
- `main.py` — CLI
- `sample_tasks.json` — sample input
- `tests/test_research_budget_planner.py` — unit tests (7 passing)
- `REPORT.md` — build report
