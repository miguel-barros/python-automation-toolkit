"""Tests with stdlib unittest, so they run on any machine."""
import tempfile
import unittest
from pathlib import Path

from automation.dedupe import dedupe
from automation.report import summarize_csv
from automation.retry import retry


class DedupeTest(unittest.TestCase):
    def test_preserves_order(self):
        self.assertEqual(dedupe([3, 1, 3, 2, 1]), [3, 1, 2])


class RetryTest(unittest.TestCase):
    def test_succeeds_on_third_attempt(self):
        calls = {"n": 0}

        def flaky():
            calls["n"] += 1
            if calls["n"] < 3:
                raise RuntimeError("transient failure (mock)")
            return "ok"

        self.assertEqual(retry(flaky, attempts=3, sleep=lambda _: None), "ok")

    def test_exhausts_attempts(self):
        with self.assertRaises(RuntimeError):
            retry(lambda: (_ for _ in ()).throw(RuntimeError("x")), attempts=2, sleep=lambda _: None)


class ReportTest(unittest.TestCase):
    def test_totals_by_category(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "expenses.csv"
            path.write_text("category,amount_cents\nA,100\nB,-50\nA,25\n", encoding="utf-8")
            self.assertEqual(summarize_csv(path), {"A": 125, "B": -50})


if __name__ == "__main__":
    unittest.main()
