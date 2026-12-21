import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from dsa.arrays import (
    max_subarray, merge_intervals, missing_number, move_zeroes,
    product_except_self, rotate,
)
from dsa.hashmap import (
    contains_duplicate, first_unique_char, group_anagrams,
    subarray_sum_equals_k, two_sum,
)
from dsa.strings import (
    compress_string, find_substring, longest_common_prefix,
    longest_palindromic_substring, reverse_words, roman_to_int,
)
from dsa.two_pointers import (
    container_with_most_water, is_palindrome, remove_duplicates_sorted,
    three_sum, two_sum_sorted,
)


class TestArrays(unittest.TestCase):
    def test_max_subarray(self):
        self.assertEqual(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6)
        self.assertEqual(max_subarray([-3, -1]), -1)

    def test_product_except_self(self):
        self.assertEqual(product_except_self([1, 2, 3, 4]), [24, 12, 8, 6])
        self.assertEqual(product_except_self([-1, 1, 0, -3, 3]), [0, 0, 9, 0, 0])

    def test_rotate(self):
        self.assertEqual(rotate([1, 2, 3, 4, 5], 2), [4, 5, 1, 2, 3])
        self.assertEqual(rotate([], 3), [])
        self.assertEqual(rotate([1, 2], 4), [1, 2])

    def test_move_zeroes(self):
        self.assertEqual(move_zeroes([0, 1, 0, 3, 12]), [1, 3, 12, 0, 0])
        self.assertEqual(move_zeroes([0, 0]), [0, 0])

    def test_missing_number(self):
        self.assertEqual(missing_number([3, 0, 1]), 2)
        self.assertEqual(missing_number([0, 1]), 2)

    def test_merge_intervals(self):
        self.assertEqual(
            merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]),
            [[1, 6], [8, 10], [15, 18]],
        )
        self.assertEqual(merge_intervals([]), [])


class TestStrings(unittest.TestCase):
    def test_reverse_words(self):
        self.assertEqual(reverse_words("  the sky  is blue "), "blue is sky the")

    def test_longest_common_prefix(self):
        self.assertEqual(longest_common_prefix(["flower", "flow", "flight"]), "fl")
        self.assertEqual(longest_common_prefix(["dog", "racecar"]), "")
        self.assertEqual(longest_common_prefix([]), "")

    def test_roman_to_int(self):
        self.assertEqual(roman_to_int("MCMXCIV"), 1994)
        self.assertEqual(roman_to_int("LVIII"), 58)

    def test_find_substring(self):
        self.assertEqual(find_substring("sadbutsad", "sad"), 0)
        self.assertEqual(find_substring("aaaaab", "aaab"), 2)
        self.assertEqual(find_substring("leetcode", "leeto"), -1)
        self.assertEqual(find_substring("abc", ""), 0)

    def test_longest_palindrome(self):
        self.assertIn(longest_palindromic_substring("babad"), ("bab", "aba"))
        self.assertEqual(longest_palindromic_substring("cbbd"), "bb")
        self.assertEqual(longest_palindromic_substring(""), "")

    def test_compress(self):
        self.assertEqual(compress_string("aabcccccaaa"), "a2b1c5a3")
        self.assertEqual(compress_string("abc"), "abc")


class TestHashmap(unittest.TestCase):
    def test_two_sum(self):
        self.assertEqual(two_sum([2, 7, 11, 15], 9), [0, 1])
        self.assertEqual(two_sum([1, 2], 10), [])

    def test_group_anagrams(self):
        result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
        self.assertEqual(
            sorted(sorted(g) for g in result),
            [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]],
        )

    def test_first_unique(self):
        self.assertEqual(first_unique_char("leetcode"), 0)
        self.assertEqual(first_unique_char("aabb"), -1)

    def test_contains_duplicate(self):
        self.assertTrue(contains_duplicate([1, 2, 3, 1]))
        self.assertFalse(contains_duplicate([1, 2, 3]))

    def test_subarray_sum(self):
        self.assertEqual(subarray_sum_equals_k([1, 1, 1], 2), 2)
        self.assertEqual(subarray_sum_equals_k([1, -1, 0], 0), 3)


class TestTwoPointers(unittest.TestCase):
    def test_palindrome(self):
        self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))
        self.assertFalse(is_palindrome("race a car"))

    def test_two_sum_sorted(self):
        self.assertEqual(two_sum_sorted([2, 7, 11, 15], 9), [1, 2])
        self.assertEqual(two_sum_sorted([1, 2], 9), [])

    def test_three_sum(self):
        self.assertEqual(
            three_sum([-1, 0, 1, 2, -1, -4]), [[-1, -1, 2], [-1, 0, 1]]
        )
        self.assertEqual(three_sum([0, 1, 1]), [])

    def test_container(self):
        self.assertEqual(container_with_most_water([1, 8, 6, 2, 5, 4, 8, 3, 7]), 49)
        self.assertEqual(container_with_most_water([1, 1]), 1)

    def test_remove_duplicates(self):
        self.assertEqual(remove_duplicates_sorted([1, 1, 2]), (2, [1, 2]))
        self.assertEqual(remove_duplicates_sorted([]), (0, []))


if __name__ == "__main__":
    unittest.main()
