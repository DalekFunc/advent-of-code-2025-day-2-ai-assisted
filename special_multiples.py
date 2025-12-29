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


def sum_multiples_in_inclusive_range(start: int, end: int, divisor: int) -> int:
    """Sum integers x in [start, end] such that x % divisor == 0."""
    if divisor <= 0:
        raise ValueError("divisor must be positive")
    if start > end:
        start, end = end, start

    first_k = (start + divisor - 1) // divisor  # ceil(start/divisor)
    last_k = end // divisor
    if last_k < first_k:
        return 0

    n = last_k - first_k + 1
    # Sum of integers k from first_k..last_k is (first_k + last_k) * n / 2
    return divisor * (first_k + last_k) * n // 2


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


def sum_pattern_multiple_values(start: int, end: int) -> int:
    """Sum the values of all pattern multiples within [start, end] (inclusive)."""
    if start > end:
        start, end = end, start

    total = 0
    for level in iter_levels_up_to(end):
        s = max(start, level.window_start)
        e = min(end, level.window_end)
        if s > e:
            continue
        total += sum_multiples_in_inclusive_range(s, e, level.divisor)
    return total


def parse_inclusive_ranges(text: str) -> Tuple[Tuple[int, int], ...]:
    """
    Parse comma-separated inclusive ranges.

    Accepted forms (with arbitrary surrounding whitespace/newlines):
    - "11-22,95-115,998-1012"
    - "11-22, 95-115," (trailing comma allowed)
    - "42" (treated as 42-42)
    """
    raw = text.strip()
    if not raw:
        return ()

    ranges: list[Tuple[int, int]] = []
    for idx, token in enumerate(raw.split(","), start=1):
        part = token.strip()
        if not part:
            # Allow empty segments (e.g. trailing comma, or ",,")
            continue

        if "-" in part:
            left, right = part.split("-", 1)
            left_s, right_s = left.strip(), right.strip()
            if not left_s or not right_s:
                raise ValueError(f"Invalid range segment at position {idx}: {part!r}")
            a = int(left_s)
            b = int(right_s)
        else:
            a = b = int(part)

        if a > b:
            a, b = b, a
        ranges.append((a, b))

    return tuple(ranges)


def sum_pattern_multiples_for_ranges(ranges: Iterable[Tuple[int, int]]) -> int:
    """Sum pattern-multiple counts across multiple inclusive ranges."""
    total = 0
    for start, end in ranges:
        c, _ = count_pattern_multiples(start, end)
        total += c
    return total


def sum_pattern_multiple_values_for_ranges(ranges: Iterable[Tuple[int, int]]) -> int:
    """Sum the values of all pattern multiples across multiple inclusive ranges."""
    total = 0
    for start, end in ranges:
        total += sum_pattern_multiple_values(start, end)
    return total


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description=(
            "Read a comma-separated list of inclusive ranges from a file and sum the pattern-multiple counts. "
            "Examples: 10..99 uses divisor 11; 1000..9999 uses divisor 101; 100000..999999 uses divisor 1001; etc."
        )
    )
    p.add_argument("path", help="path to text file containing comma-separated inclusive ranges")
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    with open(args.path, "r", encoding="utf-8") as f:
        text = f.read()
    ranges = parse_inclusive_ranges(text)
    total_count = sum_pattern_multiples_for_ranges(ranges)
    total_value_sum = sum_pattern_multiple_values_for_ranges(ranges)
    print(total_count)
    print(total_value_sum)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

