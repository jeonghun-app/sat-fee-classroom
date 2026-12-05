"""Meaningful checks for arithmetic and the command-line teaching flow."""

from decimal import Decimal
from pathlib import Path
import subprocess
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sat_fee_classroom import InputError, amount_fixed, fee_sats, fixed_budget

SCRIPT = Path(__file__).resolve().parents[1] / "sat_fee_classroom.py"


class ArithmeticTests(unittest.TestCase):
    def test_round_once_after_multiplication(self):
        self.assertEqual(fee_sats(225, Decimal("1.25")), 282)
        self.assertEqual(fee_sats(150, Decimal("0.75")), 113)
        self.assertEqual(fee_sats(2, Decimal("0.25")), 1)
        self.assertEqual(fee_sats(2, Decimal("0")), 0)
        # Larger than Decimal's default 28-digit arithmetic precision.
        self.assertEqual(fee_sats(10**30, Decimal("0.000000000000000000000000000001")), 1)
        self.assertEqual(fee_sats(10**30 + 1, Decimal("0.000000000000000000000000000001")), 2)

    def test_both_modes_and_shortfall_boundary(self):
        self.assertEqual(amount_fixed(10000, 282), 10282)
        self.assertEqual(fixed_budget(10000, 282), (9718, 0))
        self.assertEqual(fixed_budget(200, 282), (0, 83))
        self.assertEqual(fixed_budget(282, 282), (0, 1))
        self.assertEqual(fixed_budget(283, 282), (1, 0))

    def test_reject_invalid_direct_inputs(self):
        for vbytes, rate in [(0, Decimal("1")), (True, Decimal("1")),
                              (1, Decimal("-1")), (1, Decimal("NaN"))]:
            with self.subTest(vbytes=vbytes, rate=rate), self.assertRaises(InputError):
                fee_sats(vbytes, rate)
        with self.assertRaises(InputError):
            fixed_budget(0, 1)


class CliTests(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *args],
                              capture_output=True, text=True, check=False)

    def test_amount_and_budget_examples(self):
        common = ("--vbytes", "225", "--rate", "1.25")
        amount = self.run_cli(*common, "--amount-sats", "10000")
        self.assertEqual(amount.returncode, 0)
        self.assertIn("Hypothetical fee: 282 sats", amount.stdout)
        self.assertIn("Total sender cost: 10282 sats", amount.stdout)
        budget = self.run_cli(*common, "--budget-sats", "10000")
        self.assertEqual(budget.returncode, 0)
        self.assertIn("Received amount after fee: 9718 sats", budget.stdout)

    def test_insufficient_budget_exit_and_shortfall(self):
        result = self.run_cli("--vbytes", "225", "--rate", "1.25",
                              "--budget-sats", "200")
        self.assertEqual(result.returncode, 2)
        self.assertIn("insufficient budget", result.stdout)
        self.assertIn("Shortfall to cover fee and leave 1 sat: 83 sats", result.stdout)

    def test_invalid_and_exclusive_inputs(self):
        for args in [
            ("--vbytes", "0", "--rate", "1", "--budget-sats", "5"),
            ("--vbytes", "1", "--rate", "-1", "--budget-sats", "5"),
            ("--vbytes", "1", "--rate", "1e2", "--budget-sats", "5"),
            ("--vbytes", "1", "--rate", "1", "--budget-sats", "0"),
            ("--vbytes", "1", "--rate", "1", "--budget-sats", "5", "--amount-sats", "5"),
        ]:
            with self.subTest(args=args):
                result = self.run_cli(*args)
                self.assertEqual(result.returncode, 2)
                self.assertIn("error:", result.stderr)


if __name__ == "__main__":
    unittest.main()
