# advent-of-code-2025-day-2-ai-assisted

## Pattern-multiples counter (Python 3)

Counts numbers in an inclusive range \([start, end]\) that are multiples of:

- 11 within 10..99
- 101 within 1000..9999
- 1001 within 100000..999999
- etc (for (2*m)-digit numbers, divisor is 10^m + 1)

Run:

```bash
echo "11-22,95-115,998-1012," > ranges.txt
python3 special_multiples.py ranges.txt
```

Output:
- Line 1: total count of special multiples across all ranges
- Line 2: sum of the special-multiple values across all ranges
