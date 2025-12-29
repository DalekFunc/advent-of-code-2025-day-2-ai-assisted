#!/usr/bin/env python3
from __future__ import annotations

import argparse
import itertools
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


SPECIAL_BASES: tuple[int, ...] = (3, 5)


@dataclass(frozen=True, slots=True)
class IntRange:
    start: int
    end: int  # inclusive

    def __post_init__(self) -> None:
        if self.start > self.end:
            raise ValueError(f"Invalid range {self.start}-{self.end}: start > end")


def _parse_int(s: str) -> int:
    s = s.strip()
    if not s:
        raise ValueError("Empty integer")
    return int(s, 10)


def parse_ranges(text: str) -> list[IntRange]:
    """
    Parse comma-separated inclusive ranges from a string.

    Accepts:
    - Whitespace/newlines anywhere
    - Trailing commas
    - Tokens like "11-22" or single "15"
    """
    tokens = [t.strip() for t in text.replace("\n", " ").split(",")]
    ranges: list[IntRange] = []
    for tok in tokens:
        if not tok:
            continue
        if "-" in tok:
            parts = tok.split("-")
            if len(parts) != 2:
                raise ValueError(f"Invalid range token: {tok!r}")
            a = _parse_int(parts[0])
            b = _parse_int(parts[1])
            ranges.append(IntRange(a, b))
        else:
            x = _parse_int(tok)
            ranges.append(IntRange(x, x))
    return ranges


def _count_multiples_in_inclusive_range(r: IntRange, k: int) -> int:
    if k <= 0:
        raise ValueError("k must be positive")
    # Count of multiples of k in [a, b] is floor(b/k) - floor((a-1)/k)
    a, b = r.start, r.end
    return b // k - ((a - 1) // k)


def _lcm(a: int, b: int) -> int:
    return abs(a // math.gcd(a, b) * b)


def count_special_multiples(r: IntRange, bases: Iterable[int] = SPECIAL_BASES) -> int:
    """
    Count numbers in range divisible by any of `bases` (inclusive).
    Uses inclusion-exclusion over lcms.
    """
    bases_tuple = tuple(int(x) for x in bases)
    if not bases_tuple:
        return 0
    if any(b <= 0 for b in bases_tuple):
        raise ValueError("All bases must be positive integers")

    total = 0
    for size in range(1, len(bases_tuple) + 1):
        for subset in itertools.combinations(bases_tuple, size):
            l = subset[0]
            for x in subset[1:]:
                l = _lcm(l, x)
            c = _count_multiples_in_inclusive_range(r, l)
            total += c if (size % 2 == 1) else -c
    return total


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        description=(
            "Parse comma-separated inclusive ranges from a file and sum the "
            "count of 'special multiples' (divisible by 3 or 5) across ranges."
        )
    )
    p.add_argument("path", type=Path, help="Path to input text file")
    args = p.parse_args(argv)

    text = args.path.read_text(encoding="utf-8")
    ranges = parse_ranges(text)

    total = 0
    for r in ranges:
        total += count_special_multiples(r)

    print(total)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

