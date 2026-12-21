import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from dsa.dp import (
    climb_stairs, coin_change, edit_distance, house_robber,
    longest_increasing_subsequence,
)
from dsa.graphs import (
    bfs_shortest_path, count_components, dijkstra, topological_sort,
)
from dsa.trees import (
    TreeNode, inorder, is_valid_bst, level_order,
    lowest_common_ancestor_bst, max_depth,
)


def sample_bst() -> TreeNode:
    #       6
    #      / \
    #     2   8
    #    / \ / \
    #   0  4 7  9
    return TreeNode(
        6,
        TreeNode(2, TreeNode(0), TreeNode(4)),
        TreeNode(8, TreeNode(7), TreeNode(9)),
    )


class TestTrees(unittest.TestCase):
    def test_inorder(self):
        self.assertEqual(inorder(sample_bst()), [0, 2, 4, 6, 7, 8, 9])
        self.assertEqual(inorder(None), [])

    def test_level_order(self):
        self.assertEqual(level_order(sample_bst()), [[6], [2, 8], [0, 4, 7, 9]])
        self.assertEqual(level_order(None), [])

    def test_max_depth(self):
        self.assertEqual(max_depth(sample_bst()), 3)
        self.assertEqual(max_depth(None), 0)

    def test_valid_bst(self):
        self.assertTrue(is_valid_bst(sample_bst()))
        self.assertFalse(is_valid_bst(TreeNode(5, TreeNode(1), TreeNode(4))))
        self.assertTrue(is_valid_bst(None))

    def test_lca_bst(self):
        self.assertEqual(lowest_common_ancestor_bst(sample_bst(), 2, 8), 6)
        self.assertEqual(lowest_common_ancestor_bst(sample_bst(), 0, 4), 2)


class TestGraphs(unittest.TestCase):
    def test_bfs_shortest_path(self):
        graph = {0: [1, 2], 1: [3], 2: [3], 3: [4]}
        self.assertEqual(bfs_shortest_path(graph, 0, 4), 3)
        self.assertEqual(bfs_shortest_path(graph, 4, 0), -1)
        self.assertEqual(bfs_shortest_path(graph, 2, 2), 0)

    def test_count_components(self):
        self.assertEqual(count_components(5, [[0, 1], [1, 2], [3, 4]]), 2)
        self.assertEqual(count_components(3, []), 3)

    def test_topological_sort(self):
        order = topological_sort(4, [[0, 1], [0, 2], [1, 3], [2, 3]])
        self.assertLess(order.index(0), order.index(1))
        self.assertLess(order.index(1), order.index(3))
        self.assertEqual(topological_sort(2, [[0, 1], [1, 0]]), [])

    def test_dijkstra(self):
        graph = {0: [(1, 4), (2, 1)], 2: [(1, 2), (3, 5)], 1: [(3, 1)]}
        self.assertEqual(dijkstra(graph, 0), {0: 0, 2: 1, 1: 3, 3: 4})


class TestDP(unittest.TestCase):
    def test_climb_stairs(self):
        self.assertEqual(climb_stairs(2), 2)
        self.assertEqual(climb_stairs(5), 8)

    def test_coin_change(self):
        self.assertEqual(coin_change([1, 2, 5], 11), 3)
        self.assertEqual(coin_change([2], 3), -1)
        self.assertEqual(coin_change([1], 0), 0)

    def test_lis(self):
        self.assertEqual(
            longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]), 4
        )
        self.assertEqual(longest_increasing_subsequence([]), 0)

    def test_house_robber(self):
        self.assertEqual(house_robber([2, 7, 9, 3, 1]), 12)
        self.assertEqual(house_robber([]), 0)

    def test_edit_distance(self):
        self.assertEqual(edit_distance("horse", "ros"), 3)
        self.assertEqual(edit_distance("intention", "execution"), 5)
        self.assertEqual(edit_distance("", "abc"), 3)


if __name__ == "__main__":
    unittest.main()
