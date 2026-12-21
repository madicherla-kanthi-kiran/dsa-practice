"""Binary-tree patterns: DFS, BFS, and BST properties."""

from collections import deque
from dataclasses import dataclass


@dataclass
class TreeNode:
    val: int
    left: "TreeNode | None" = None
    right: "TreeNode | None" = None


def inorder(root: TreeNode | None) -> list[int]:
    """Iterative inorder traversal. Time O(n), space O(h)."""
    result: list[int] = []
    stack: list[TreeNode] = []
    node = root
    while node or stack:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        result.append(node.val)
        node = node.right
    return result


def level_order(root: TreeNode | None) -> list[list[int]]:
    """Breadth-first traversal by level. Time O(n), space O(n)."""
    if not root:
        return []
    result: list[list[int]] = []
    queue = deque([root])
    while queue:
        level = [queue.popleft() for _ in range(len(queue))]
        result.append([node.val for node in level])
        for node in level:
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    return result


def max_depth(root: TreeNode | None) -> int:
    """Time O(n), space O(h)."""
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


def is_valid_bst(root: TreeNode | None) -> bool:
    """Range-check recursion. Time O(n), space O(h)."""

    def check(node: TreeNode | None, low: float, high: float) -> bool:
        if not node:
            return True
        if not low < node.val < high:
            return False
        return check(node.left, low, node.val) and check(node.right, node.val, high)

    return check(root, float("-inf"), float("inf"))


def lowest_common_ancestor_bst(
    root: TreeNode, p: int, q: int
) -> int:
    """Use BST ordering to walk down. Time O(h), space O(1)."""
    node = root
    while True:
        if p < node.val and q < node.val:
            node = node.left  # type: ignore[assignment]
        elif p > node.val and q > node.val:
            node = node.right  # type: ignore[assignment]
        else:
            return node.val
