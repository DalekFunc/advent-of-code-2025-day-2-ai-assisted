import unittest

from special_multiples import (
    count_pattern_multiples,
    parse_inclusive_ranges,
    sum_pattern_multiple_values,
    sum_pattern_multiple_values_for_ranges,
    sum_pattern_multiples_for_ranges,
)


class TestSpecialMultiples(unittest.TestCase):
    def test_two_digit_window_10_99(self) -> None:
        total, breakdown = count_pattern_multiples(10, 99)
        self.assertEqual(total, 9)  # 11,22,...,99
        self.assertEqual(len(breakdown), 1)
        self.assertEqual(breakdown[0].level.divisor, 11)
        self.assertEqual(breakdown[0].count, 9)

    def test_four_digit_window_1000_9999(self) -> None:
        total, breakdown = count_pattern_multiples(1000, 9999)
        self.assertEqual(total, 90)  # 1010..9999, k=10..99
        self.assertEqual(len(breakdown), 1)
        self.assertEqual(breakdown[0].level.divisor, 101)
        self.assertEqual(breakdown[0].count, 90)

    def test_six_digit_window_100000_999999(self) -> None:
        total, breakdown = count_pattern_multiples(100000, 999999)
        self.assertEqual(total, 900)  # 100100..999999, k=100..999
        self.assertEqual(len(breakdown), 1)
        self.assertEqual(breakdown[0].level.divisor, 1001)
        self.assertEqual(breakdown[0].count, 900)

    def test_cross_window_sum(self) -> None:
        total, _ = count_pattern_multiples(10, 9999)
        self.assertEqual(total, 9 + 90)

    def test_outside_windows(self) -> None:
        total, breakdown = count_pattern_multiples(0, 9)
        self.assertEqual(total, 0)
        self.assertEqual(breakdown, ())

    def test_single_value_hit(self) -> None:
        total, breakdown = count_pattern_multiples(1111, 1111)
        self.assertEqual(total, 1)  # 1111 = 101 * 11, inside 4-digit window
        self.assertEqual(len(breakdown), 1)
        self.assertEqual(breakdown[0].level.divisor, 101)
        self.assertEqual(breakdown[0].count, 1)

    def test_reversed_inputs(self) -> None:
        total1, _ = count_pattern_multiples(99, 10)
        total2, _ = count_pattern_multiples(10, 99)
        self.assertEqual(total1, total2)

    def test_parse_inclusive_ranges_basic(self) -> None:
        self.assertEqual(parse_inclusive_ranges("11-22,95-115,998-1012"), ((11, 22), (95, 115), (998, 1012)))

    def test_parse_inclusive_ranges_allows_trailing_comma_and_newlines(self) -> None:
        text = "11-22,95-115,\n998-1012,\n\n"
        self.assertEqual(parse_inclusive_ranges(text), ((11, 22), (95, 115), (998, 1012)))

    def test_sum_pattern_multiples_for_ranges(self) -> None:
        # Two disjoint windows: 10..99 contributes 9, 1000..9999 contributes 90.
        ranges = ((10, 99), (1000, 9999))
        self.assertEqual(sum_pattern_multiples_for_ranges(ranges), 9 + 90)

    def test_sum_pattern_multiple_values_single_window(self) -> None:
        # 11+22+...+99 = 11 * (1+2+...+9) = 11 * 45 = 495
        self.assertEqual(sum_pattern_multiple_values(10, 99), 495)

    def test_sum_pattern_multiple_values_for_ranges(self) -> None:
        # 4-digit window uses divisor 101; multiples are 101*k for k=10..99.
        sum_4_digit = 101 * (10 + 99) * 90 // 2  # 101 * sum_{k=10..99} k
        ranges = ((10, 99), (1000, 9999))
        self.assertEqual(sum_pattern_multiple_values_for_ranges(ranges), 495 + sum_4_digit)


if __name__ == "__main__":
    unittest.main()

