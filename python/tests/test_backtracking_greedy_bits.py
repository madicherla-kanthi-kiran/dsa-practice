"""Tests for backtracking, greedy, and bits/matrix patterns (15 problems)."""

import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from dsa.backtracking import (
    combination_sum,
    generate_parentheses,
    permutations,
    subsets,
    word_search,
)
from dsa.bits_matrix import (
    counting_bits,
    hamming_weight,
    rotate_matrix,
    single_number,
    spiral_order,
)
from dsa.greedy import (
    can_jump,
    gas_station,
    max_non_overlapping,
    min_jumps,
    partition_labels,
)


class BacktrackingTests(unittest.TestCase):
    def test_subsets(self):
        self.assertEqual(
            sorted(map(tuple, subsets([1, 2, 3]))),
            [(), (1,), (1, 2), (1, 2, 3), (1, 3), (2,), (2, 3), (3,)],
        )
        self.assertEqual(subsets([]), [[]])

    def test_permutations(self):
        self.assertEqual(len(permutations([1, 2, 3])), 6)
        self.assertIn([2, 1, 3], permutations([1, 2, 3]))
        self.assertEqual(permutations([]), [[]])
        self.assertEqual(permutations([7]), [[7]])

    def test_combination_sum(self):
        self.assertEqual(
            combination_sum([2, 3, 6, 7], 7), [[2, 2, 3], [7]]
        )
        self.assertEqual(combination_sum([2], 1), [])
        self.assertEqual(combination_sum([2, 2, 3], 5), [[2, 3]])

    def test_generate_parentheses(self):
        self.assertEqual(
            generate_parentheses(3),
            ["((()))", "(()())", "(())()", "()(())", "()()()"],
        )
        self.assertEqual(generate_parentheses(1), ["()"])
        self.assertEqual(generate_parentheses(0), [""])

    def test_word_search(self):
        board = [["A", "B", "C"], ["S", "F", "E"], ["A", "D", "E"]]
        original = copy.deepcopy(board)
        self.assertTrue(word_search(board, "ABCEED"))
        self.assertFalse(word_search(board, "ABCB"))  # would reuse B
        self.assertEqual(board, original)  # board restored
        self.assertFalse(word_search([], "A"))
        self.assertFalse(word_search(board, ""))


class GreedyTests(unittest.TestCase):
    def test_can_jump(self):
        self.assertTrue(can_jump([2, 3, 1, 1, 4]))
        self.assertFalse(can_jump([3, 2, 1, 0, 4]))
        self.assertTrue(can_jump([0]))

    def test_min_jumps(self):
        self.assertEqual(min_jumps([2, 3, 1, 1, 4]), 2)
        self.assertEqual(min_jumps([1, 1, 1, 1]), 3)
        self.assertEqual(min_jumps([0]), 0)
        self.assertEqual(min_jumps([1, 0, 1]), -1)

    def test_gas_station(self):
        self.assertEqual(gas_station([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]), 3)
        self.assertEqual(gas_station([2, 3, 4], [3, 4, 3]), -1)
        self.assertEqual(gas_station([5], [4]), 0)

    def test_max_non_overlapping(self):
        self.assertEqual(
            max_non_overlapping([[1, 2], [2, 3], [3, 4], [1, 3]]), 3
        )
        self.assertEqual(max_non_overlapping([]), 0)
        self.assertEqual(max_non_overlapping([[1, 10], [2, 3], [4, 5]]), 2)

    def test_partition_labels(self):
        self.assertEqual(partition_labels("ababcbacadefegdehijhklij"), [9, 7, 8])
        self.assertEqual(partition_labels("abc"), [1, 1, 1])
        self.assertEqual(partition_labels(""), [])


class BitsMatrixTests(unittest.TestCase):
    def test_single_number(self):
        self.assertEqual(single_number([4, 1, 2, 1, 2]), 4)
        self.assertEqual(single_number([-1, -1, 7]), 7)
        self.assertEqual(single_number([9]), 9)

    def test_hamming_weight(self):
        self.assertEqual(hamming_weight(0), 0)
        self.assertEqual(hamming_weight(11), 3)  # 1011
        self.assertEqual(hamming_weight(2**32 - 1), 32)

    def test_counting_bits(self):
        self.assertEqual(counting_bits(5), [0, 1, 1, 2, 1, 2])
        self.assertEqual(counting_bits(0), [0])

    def test_spiral_order(self):
        self.assertEqual(
            spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]]),
            [1, 2, 3, 6, 9, 8, 7, 4, 5],
        )
        self.assertEqual(spiral_order([[1, 2], [3, 4]]), [1, 2, 4, 3])
        self.assertEqual(spiral_order([[1], [2], [3]]), [1, 2, 3])
        self.assertEqual(spiral_order([]), [])

    def test_rotate_matrix(self):
        self.assertEqual(
            rotate_matrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]]),
            [[7, 4, 1], [8, 5, 2], [9, 6, 3]],
        )
        self.assertEqual(rotate_matrix([[5]]), [[5]])
        self.assertEqual(rotate_matrix([]), [])


if __name__ == "__main__":
    unittest.main()
