import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from dsa.binary_search import (
    binary_search, first_last_position, min_in_rotated, rotated_search,
    search_insert,
)
from dsa.sliding_window import (
    find_anagrams, longest_repeating_char_replacement,
    longest_substring_without_repeat, max_sum_subarray_k, min_subarray_len,
)
from dsa.stack import MinStack, daily_temperatures, eval_rpn, valid_parentheses


class TestSlidingWindow(unittest.TestCase):
    def test_max_sum_k(self):
        self.assertEqual(max_sum_subarray_k([2, 1, 5, 1, 3, 2], 3), 9)
        with self.assertRaises(ValueError):
            max_sum_subarray_k([1], 2)

    def test_longest_without_repeat(self):
        self.assertEqual(longest_substring_without_repeat("abcabcbb"), 3)
        self.assertEqual(longest_substring_without_repeat("bbbbb"), 1)
        self.assertEqual(longest_substring_without_repeat(""), 0)

    def test_min_subarray_len(self):
        self.assertEqual(min_subarray_len(7, [2, 3, 1, 2, 4, 3]), 2)
        self.assertEqual(min_subarray_len(15, [1, 2, 3]), 0)

    def test_find_anagrams(self):
        self.assertEqual(find_anagrams("cbaebabacd", "abc"), [0, 6])
        self.assertEqual(find_anagrams("ab", "abc"), [])

    def test_char_replacement(self):
        self.assertEqual(longest_repeating_char_replacement("ABAB", 2), 4)
        self.assertEqual(longest_repeating_char_replacement("AABABBA", 1), 4)


class TestStack(unittest.TestCase):
    def test_valid_parentheses(self):
        self.assertTrue(valid_parentheses("()[]{}"))
        self.assertFalse(valid_parentheses("(]"))
        self.assertFalse(valid_parentheses("((("))

    def test_min_stack(self):
        stack = MinStack()
        for value in (-2, 0, -3):
            stack.push(value)
        self.assertEqual(stack.get_min(), -3)
        self.assertEqual(stack.pop(), -3)
        self.assertEqual(stack.top(), 0)
        self.assertEqual(stack.get_min(), -2)

    def test_daily_temperatures(self):
        self.assertEqual(
            daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]),
            [1, 1, 4, 2, 1, 1, 0, 0],
        )
        self.assertEqual(daily_temperatures([30, 30]), [0, 0])

    def test_eval_rpn(self):
        self.assertEqual(eval_rpn(["2", "1", "+", "3", "*"]), 9)
        self.assertEqual(eval_rpn(["4", "13", "5", "/", "+"]), 6)
        self.assertEqual(eval_rpn(["-7", "2", "/"]), -3)  # truncates to zero


class TestBinarySearch(unittest.TestCase):
    def test_binary_search(self):
        self.assertEqual(binary_search([-1, 0, 3, 5, 9, 12], 9), 4)
        self.assertEqual(binary_search([-1, 0, 3], 2), -1)

    def test_search_insert(self):
        self.assertEqual(search_insert([1, 3, 5, 6], 5), 2)
        self.assertEqual(search_insert([1, 3, 5, 6], 2), 1)
        self.assertEqual(search_insert([1, 3, 5, 6], 7), 4)

    def test_first_last(self):
        self.assertEqual(first_last_position([5, 7, 7, 8, 8, 10], 8), [3, 4])
        self.assertEqual(first_last_position([5, 7], 6), [-1, -1])

    def test_rotated_search(self):
        self.assertEqual(rotated_search([4, 5, 6, 7, 0, 1, 2], 0), 4)
        self.assertEqual(rotated_search([4, 5, 6, 7, 0, 1, 2], 3), -1)
        self.assertEqual(rotated_search([1], 1), 0)

    def test_min_in_rotated(self):
        self.assertEqual(min_in_rotated([3, 4, 5, 1, 2]), 1)
        self.assertEqual(min_in_rotated([11, 13, 15, 17]), 11)


if __name__ == "__main__":
    unittest.main()
