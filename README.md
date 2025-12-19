# advent-of-code-2025-day-2-ai-assisted

## Pattern-multiples counter (Python 3)

Counts numbers in an inclusive range \([start, end]\) that are multiples of:

- 11 within 10..99
- 101 within 1000..9999
- 1001 within 100000..999999
- etc (for (2*m)-digit numbers, divisor is 10^m + 1)

Run:

```bash
python3 special_multiples.py 10 99 --breakdown
python3 special_multiples.py 1000 9999 --breakdown
python3 special_multiples.py 100000 999999 --breakdown
```
