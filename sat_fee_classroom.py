"""Offline classroom arithmetic for hypothetical Bitcoin on-chain fees."""

import argparse
from decimal import Decimal
import re


class InputError(ValueError):
    """A classroom input is invalid."""


def positive_sats(value):
    if not re.fullmatch(r"[0-9]+", value) or int(value) < 1:
        raise argparse.ArgumentTypeError("use a positive whole number of satoshis")
    return int(value)


def positive_vbytes(value):
    if not re.fullmatch(r"[0-9]+", value) or int(value) < 1:
        raise argparse.ArgumentTypeError("use a positive whole number of virtual bytes")
    return int(value)


def nonnegative_rate(value):
    if not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", value):
        raise argparse.ArgumentTypeError("use a nonnegative decimal sat/vB rate")
    return Decimal(value)


def fee_sats(vbytes, rate):
    """Round a hypothetical fee up to a whole satoshi."""
    if not isinstance(vbytes, int) or isinstance(vbytes, bool) or vbytes < 1:
        raise InputError("vbytes must be a positive integer")
    if not isinstance(rate, Decimal) or not rate.is_finite() or rate < 0:
        raise InputError("rate must be a nonnegative finite Decimal")
    sign, digits, exponent = rate.as_tuple()
    numerator = int("".join(str(digit) for digit in digits))
    if exponent >= 0:
        return vbytes * numerator * (10 ** exponent)
    denominator = 10 ** (-exponent)
    return (vbytes * numerator + denominator - 1) // denominator


def amount_fixed(amount_sats, fee):
    """Return the sender's total when the intended received amount is fixed."""
    if not isinstance(amount_sats, int) or isinstance(amount_sats, bool) or amount_sats < 1:
        raise InputError("amount must be a positive integer")
    if not isinstance(fee, int) or isinstance(fee, bool) or fee < 0:
        raise InputError("fee must be a nonnegative integer")
    return amount_sats + fee


def fixed_budget(budget_sats, fee):
    """Return (received sats, shortfall to send at least one sat)."""
    if not isinstance(budget_sats, int) or isinstance(budget_sats, bool) or budget_sats < 1:
        raise InputError("budget must be a positive integer")
    if not isinstance(fee, int) or isinstance(fee, bool) or fee < 0:
        raise InputError("fee must be a nonnegative integer")
    received = budget_sats - fee
    return (received, 0) if received >= 1 else (0, 1 - received)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Offline hypothetical fee arithmetic; no network or live fee data."
    )
    parser.add_argument("--vbytes", required=True, type=positive_vbytes,
                        help="learner-entered positive virtual byte count")
    parser.add_argument("--rate", required=True, type=nonnegative_rate,
                        help="learner-entered nonnegative decimal sat/vB; not a recommendation")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--amount-sats", type=positive_sats,
                      help="intended received amount; sender pays fee on top")
    mode.add_argument("--budget-sats", type=positive_sats,
                      help="fixed total sender budget; fee is deducted")
    args = parser.parse_args(argv)
    fee = fee_sats(args.vbytes, args.rate)
    print(f"Hypothetical fee: {fee} sats (ceil({args.vbytes} vB × {args.rate} sat/vB))")
    if args.amount_sats is not None:
        print(f"Received amount: {args.amount_sats} sats")
        print(f"Total sender cost: {amount_fixed(args.amount_sats, fee)} sats")
        return 0
    received, shortfall = fixed_budget(args.budget_sats, fee)
    if shortfall:
        print("Status: insufficient budget for a positive received amount")
        print(f"Shortfall to cover fee and leave 1 sat: {shortfall} sats")
        return 2
    print(f"Received amount after fee: {received} sats")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
