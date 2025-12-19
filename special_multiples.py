#!/usr/bin/env python3
"""
Count "pattern multiples" within an integer range.

Pattern described by the prompt:
- For 2-digit numbers (10..99), count multiples of 11        (= 10^1 + 1)
- For 4-digit numbers (1000..9999), count multiples of 101   (= 10^2 + 1)
- For 6-digit numbers (100000..999999), count multiples of 1001 (= 10^3 + 1)
- Etc: for (2*m)-digit numbers, count multiples of (10^m + 1)

Only numbers within the corresponding (2*m)-digit window are considered for that divisor.
The input range is inclusive.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from typing import Iterable, Tuple


@dataclass(frozen=True)
class PatternLevel:
    m: int
    divisor: int
    window_start: int
    window_end: int


@dataclass(frozen=True)
class LevelCount:
    level: PatternLevel
    intersection_start: int
    intersection_end: int
    count: int


def iter_levels_up_to(max_value: int) -> Iterable[PatternLevel]:
    """
    Yield PatternLevel entries for all even-digit windows that may intersect [..max_value].
    For m=1: window 10..99, divisor 11
    For m=2: window 1000..9999, divisor 101
    ...
    """
    if max_value < 10:
        return

    m = 1
    while True:
        window_start = 10 ** (2 * m - 1)
        if window_start > max_value:
            return
        window_end = (10 ** (2 * m)) - 1
        divisor = (10**m) + 1
        yield PatternLevel(m=m, divisor=divisor, window_start=window_start, window_end=window_end)
        m += 1


def count_multiples_in_inclusive_range(start: int, end: int, divisor: int) -> int:
    """Count integers x in [start, end] such that x % divisor == 0."""
    if divisor <= 0:
        raise ValueError("divisor must be positive")
    if start > end:
        start, end = end, start

    first_k = (start + divisor - 1) // divisor  # ceil(start/divisor)
    last_k = end // divisor
    if last_k < first_k:
        return 0
    return last_k - first_k + 1


def count_pattern_multiples(start: int, end: int) -> Tuple[int, Tuple[LevelCount, ...]]:
    """
    Count all pattern multiples within [start, end] (inclusive).

    Returns: (total, per_level_breakdown)
    """
    if start > end:
        start, end = end, start

    total = 0
    breakdown: list[LevelCount] = []

    for level in iter_levels_up_to(end):
        s = max(start, level.window_start)
        e = min(end, level.window_end)
        if s > e:
            continue
        c = count_multiples_in_inclusive_range(s, e, level.divisor)
        breakdown.append(LevelCount(level=level, intersection_start=s, intersection_end=e, count=c))
        total += c

    return total, tuple(breakdown)


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description=(
            "Count pattern multiples in an inclusive integer range. "
            "Examples: 10..99 uses divisor 11; 1000..9999 uses divisor 101; 100000..999999 uses divisor 1001; etc."
        )
    )
    p.add_argument("start", type=int, help="range start (inclusive)")
    p.add_argument("end", type=int, help="range end (inclusive)")
    p.add_argument(
        "--breakdown",
        action="store_true",
        help="print per-level breakdown (divisor + digit window intersection)",
    )
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    total, breakdown = count_pattern_multiples(args.start, args.end)
    print(total)
    if args.breakdown:
        for item in breakdown:
            lvl = item.level
            print(
                f"m={lvl.m} divisor={lvl.divisor} "
                f"window=[{lvl.window_start},{lvl.window_end}] "
                f"intersect=[{item.intersection_start},{item.intersection_end}] "
                f"count={item.count}"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

