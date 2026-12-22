"""Greedy: a locally safe choice, justified by an exchange argument."""


def can_jump(nums: list[int]) -> bool:
    """Can reach last index where nums[i] is max jump length? O(n), O(1)."""
    farthest = 0
    for i, jump in enumerate(nums):
        if i > farthest:
            return False
        farthest = max(farthest, i + jump)
    return True


def min_jumps(nums: list[int]) -> int:
    """Minimum jumps to last index, or -1 if unreachable. O(n), O(1)."""
    if len(nums) <= 1:
        return 0
    jumps = current_end = farthest = 0
    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])
        if i == current_end:
            if farthest == i:
                return -1
            jumps += 1
            current_end = farthest
            if current_end >= len(nums) - 1:
                return jumps
    return jumps


def gas_station(gas: list[int], cost: list[int]) -> int:
    """Start index completing the circuit, or -1. O(n), O(1).

    If total gas < total cost impossible. Otherwise the first start
    after the lowest cumulative point works.
    """
    if sum(gas) < sum(cost):
        return -1
    tank = start = 0
    for i in range(len(gas)):
        tank += gas[i] - cost[i]
        if tank < 0:
            start = i + 1
            tank = 0
    return start


def max_non_overlapping(intervals: list[list[int]]) -> int:
    """Largest set of non-overlapping intervals. O(n log n) sort by end."""
    count = 0
    last_end = float("-inf")
    for start, end in sorted(intervals, key=lambda item: item[1]):
        if start >= last_end:
            count += 1
            last_end = end
    return count


def partition_labels(s: str) -> list[int]:
    """Split so each letter appears in one part; return part sizes. O(n)."""
    last = {ch: i for i, ch in enumerate(s)}
    sizes: list[int] = []
    start = end = 0
    for i, ch in enumerate(s):
        end = max(end, last[ch])
        if i == end:
            sizes.append(end - start + 1)
            start = i + 1
    return sizes
