"""Backtracking: choose, explore, undo. Prune before recursing."""


def subsets(nums: list[int]) -> list[list[int]]:
    """All subsets of distinct nums. Time O(n * 2^n), space O(n) extra."""
    result: list[list[int]] = []
    path: list[int] = []

    def dfs(start: int) -> None:
        result.append(path.copy())
        for i in range(start, len(nums)):
            path.append(nums[i])
            dfs(i + 1)
            path.pop()

    dfs(0)
    return result


def permutations(nums: list[int]) -> list[list[int]]:
    """All permutations of distinct nums. Time O(n * n!), space O(n) extra."""
    result: list[list[int]] = []
    path: list[int] = []
    used = [False] * len(nums)

    def dfs() -> None:
        if len(path) == len(nums):
            result.append(path.copy())
            return
        for i, value in enumerate(nums):
            if not used[i]:
                used[i] = True
                path.append(value)
                dfs()
                path.pop()
                used[i] = False

    dfs()
    return result


def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    """Combinations (reuse allowed) summing to target. Candidates positive.

    Time exponential in target/min(candidates); sorting enables pruning.
    """
    values = sorted(set(candidates))
    result: list[list[int]] = []
    path: list[int] = []

    def dfs(start: int, remaining: int) -> None:
        if remaining == 0:
            result.append(path.copy())
            return
        for i in range(start, len(values)):
            if values[i] > remaining:
                break
            path.append(values[i])
            dfs(i, remaining - values[i])  # i, not i+1: reuse allowed
            path.pop()

    if target > 0:
        dfs(0, target)
    return result


def generate_parentheses(n: int) -> list[str]:
    """All balanced strings with n pairs. Catalan-many; O(4^n / sqrt(n))."""
    result: list[str] = []
    path: list[str] = []

    def dfs(opened: int, closed: int) -> None:
        if len(path) == 2 * n:
            result.append("".join(path))
            return
        if opened < n:
            path.append("(")
            dfs(opened + 1, closed)
            path.pop()
        if closed < opened:  # never close more than opened: prefix stays valid
            path.append(")")
            dfs(opened, closed + 1)
            path.pop()

    if n >= 0:
        dfs(0, 0)
    return result


def word_search(board: list[list[str]], word: str) -> bool:
    """True if word is a 4-direction path without reusing a cell.

    Time O(rows * cols * 3^len(word)) worst case, space O(len(word)).
    """
    if not board or not board[0] or not word:
        return False
    rows, cols = len(board), len(board[0])

    def dfs(r: int, c: int, index: int) -> bool:
        if index == len(word):
            return True
        if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != word[index]:
            return False
        saved = board[r][c]
        board[r][c] = "#"  # mark visited, restore after exploring
        found = any(
            dfs(r + dr, c + dc, index + 1)
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))
        )
        board[r][c] = saved
        return found

    return any(dfs(r, c, 0) for r in range(rows) for c in range(cols))
