#!/usr/bin/env python3
"""Enumerate Fibonacci numbers with optional reporting.

Usage:
    python3 fibonacci.py [n] [--skip N] [--summary]

Prints Fibonacci numbers (starting from 0), one per line. Defaults to n=10
when no argument is given. Use --skip to omit generated values and --summary
to print the count, sum, and average of the displayed values.
"""

import argparse


def fibonacci(n: int):
    """Yield the first n Fibonacci numbers, starting from 0."""
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


def summarize(values: list[int]) -> tuple[int, int, float]:
    """Return the count, sum, and average of a sequence."""
    count = len(values)
    total = sum(values)
    return count, total, total / count if count else 0.0


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, nargs="?", default=10)
    parser.add_argument(
        "--skip",
        type=int,
        default=0,
        metavar="N",
        help="omit the first N generated values",
    )
    parser.add_argument(
        "--summary",
        action="store_true",
        help="print statistics after the sequence",
    )
    args = parser.parse_args()

    if args.n < 0:
        parser.error("n must be non-negative")
    if args.skip < 0:
        parser.error("skip must be non-negative")

    values = list(fibonacci(args.n))[args.skip :]
    for value in values:
        print(value)

    if args.summary:
        count, total, average = summarize(values)
        print(f"Count: {count}")
        print(f"Sum: {total}")
        print(f"Average: {average:.2f}")


if __name__ == "__main__":
    main()
