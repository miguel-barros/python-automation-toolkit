"""Total a CSV by category. Amounts are integer cents — floats for money, never again."""
import csv
import sys
from collections import defaultdict
from pathlib import Path


def summarize_csv(path: str | Path) -> dict[str, int]:
    totals: dict[str, int] = defaultdict(int)
    with open(path, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            totals[row["category"]] += int(row["amount_cents"])
    return dict(totals)


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: python3 -m automation.report <file.csv>")
        return 2
    for category, total in sorted(summarize_csv(argv[1]).items()):
        print(f"{category}: {total / 100:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
