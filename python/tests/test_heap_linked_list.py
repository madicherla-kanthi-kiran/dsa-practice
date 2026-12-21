import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from dsa.heap import (
    MedianFinder, kth_largest, last_stone_weight, merge_k_sorted,
    top_k_frequent,
)
from dsa.linked_list import (
    from_list, has_cycle, merge_two_sorted, middle_node,
    remove_nth_from_end, reverse_list, to_list,
)


class TestHeap(unittest.TestCase):
    def test_kth_largest(self):
        self.assertEqual(kth_largest([3, 2, 1, 5, 6, 4], 2), 5)
        self.assertEqual(kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), 4)
        with self.assertRaises(ValueError):
            kth_largest([1], 2)

    def test_top_k_frequent(self):
        self.assertEqual(top_k_frequent([1, 1, 1, 2, 2, 3], 2), [1, 2])
        self.assertEqual(top_k_frequent([1], 1), [1])
        self.assertEqual(top_k_frequent([1, 2], 0), [])

    def test_merge_k_sorted(self):
        self.assertEqual(
            merge_k_sorted([[1, 4, 5], [1, 3, 4], [2, 6]]),
            [1, 1, 2, 3, 4, 4, 5, 6],
        )
        self.assertEqual(merge_k_sorted([]), [])
        self.assertEqual(merge_k_sorted([[], [1]]), [1])

    def test_median_finder(self):
        finder = MedianFinder()
        finder.add(1)
        finder.add(2)
        self.assertEqual(finder.median(), 1.5)
        finder.add(3)
        self.assertEqual(finder.median(), 2.0)
        with self.assertRaises(ValueError):
            MedianFinder().median()

    def test_last_stone_weight(self):
        self.assertEqual(last_stone_weight([2, 7, 4, 1, 8, 1]), 1)
        self.assertEqual(last_stone_weight([1]), 1)
        self.assertEqual(last_stone_weight([]), 0)


class TestLinkedList(unittest.TestCase):
    def test_reverse_list(self):
        self.assertEqual(to_list(reverse_list(from_list([1, 2, 3, 4, 5]))),
                         [5, 4, 3, 2, 1])
        self.assertEqual(to_list(reverse_list(from_list([]))), [])

    def test_merge_two_sorted(self):
        merged = merge_two_sorted(from_list([1, 2, 4]), from_list([1, 3, 4]))
        self.assertEqual(to_list(merged), [1, 1, 2, 3, 4, 4])
        self.assertEqual(to_list(merge_two_sorted(None, from_list([0]))), [0])

    def test_has_cycle(self):
        head = from_list([3, 2, 0, -4])
        tail = head
        while tail.next is not None:
            tail = tail.next
        tail.next = head.next  # cycle back to second node
        self.assertTrue(has_cycle(head))
        self.assertFalse(has_cycle(from_list([1, 2])))
        self.assertFalse(has_cycle(None))

    def test_middle_node(self):
        self.assertEqual(middle_node(from_list([1, 2, 3, 4, 5])).val, 3)
        self.assertEqual(middle_node(from_list([1, 2, 3, 4, 5, 6])).val, 4)
        self.assertIsNone(middle_node(None))

    def test_remove_nth_from_end(self):
        self.assertEqual(
            to_list(remove_nth_from_end(from_list([1, 2, 3, 4, 5]), 2)),
            [1, 2, 3, 5],
        )
        self.assertEqual(to_list(remove_nth_from_end(from_list([1]), 1)), [])
        with self.assertRaises(ValueError):
            remove_nth_from_end(from_list([1]), 2)


if __name__ == "__main__":
    unittest.main()
