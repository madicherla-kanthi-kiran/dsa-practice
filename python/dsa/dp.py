"""Dynamic-programming basics: 1-D, knapsack-style, and 2-D DP."""

import bisect


def climb_stairs(n: int) -> int:
    """Ways to climb n stairs taking 1 or 2 steps. Time O(n), space O(1)."""
    a, b = 1, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def coin_change(coins: list[int], amount: int) -> int:
    """Fewest coins for amount, or -1. Time O(amount * len(coins))."""
    unreachable = amount + 1
    dp = [0] + [unreachable] * amount
    for value in range(1, amount + 1):
        for coin in coins:
            if coin <= value:
                dp[value] = min(dp[value], dp[value - coin] + 1)
    return dp[amount] if dp[amount] != unreachable else -1


def longest_increasing_subsequence(nums: list[int]) -> int:
    """Patience sorting. Time O(n log n), space O(n)."""
    tails: list[int] = []
    for x in nums:
        index = bisect.bisect_left(tails, x)
        if index == len(tails):
            tails.append(x)
        else:
            tails[index] = x
    return len(tails)


def house_robber(nums: list[int]) -> int:
    """Max sum with no two adjacent picks. Time O(n), space O(1)."""
    prev = current = 0
    for x in nums:
        prev, current = current, max(current, prev + x)
    return current


def edit_distance(a: str, b: str) -> int:
    """Levenshtein distance. Time O(len(a) * len(b)), space O(len(b))."""
    previous = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        current = [i]
        for j, cb in enumerate(b, 1):
            current.append(
                min(previous[j] + 1, current[j - 1] + 1, previous[j - 1] + (ca != cb))
            )
        previous = current
    return previous[-1]
