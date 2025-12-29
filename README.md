# advent-of-code-2025-day-2-ai-assisted

## Range parser + special multiples counter

This repo contains a small CLI (`main.py`) that:

- Parses **comma-separated inclusive ranges** like `11-22,95-115,...` (whitespace/newlines ok, trailing commas ok)
- For each range, counts how many integers are “special multiples”
- Sums the counts across all ranges and prints the total

### Definition of “special multiples”

By default, a number is “special” if it is divisible by **3 or 5** (see `SPECIAL_BASES` in `main.py`).

### Usage

Create a text file containing a single line (or wrapped lines) of ranges, then run:

```bash
python3 main.py path/to/input.txt
```
