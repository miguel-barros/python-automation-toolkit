# Python automation toolkit

A lot of my Python work has been automation: operational routines, cleaning up data, the report someone used to put together by hand every week. This repo collects three small pieces of that kind of work. It's a portfolio sample rather than a library I'd ask anyone to depend on, and it's plain Python with no external dependencies — clone it and it runs.

What's in here:

- `automation/dedupe.py` — removes duplicates while keeping the order things first appeared in. Sounds trivial until you need it and a bare `set()` scrambles everything.
- `automation/report.py` — reads a CSV of expenses and totals it by category. Amounts are integer cents, because float money has bitten me once and I don't plan on letting it happen again.
- `automation/retry.py` — retries with exponential backoff, so a routine that depends on a flaky service doesn't die on the first failure.

Playwright and Selenium are part of my end-to-end testing workflow, but I left them out of this repo on purpose. What I wanted here was the deterministic part: code that runs anywhere and can be tested without a browser. The tests use `unittest` from the standard library for the same reason.

## Running it

```bash
python3 -m unittest discover -s tests -v
python3 -m automation.report examples/expenses.csv
```

## Ideas for later

- A module for renaming and organizing files in bulk, another internal-automation classic
- JSON output for the report, alongside the plain text
- Structured logging in the retry helper — right now it just retries quietly

Some notes on the choices behind this are in [docs/decisions.md](docs/decisions.md).
