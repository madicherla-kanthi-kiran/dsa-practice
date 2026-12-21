"""Heap / priority-queue patterns (heapq is a min-heap)."""

import heapq
from collections import Counter


def kth_largest(nums: list[int], k: int) -> int:
    """k-th largest element. Min-heap of size k: O(n log k), space O(k)."""
    if not 1 <= k <= len(nums):
        raise ValueError("k out of range")
    heap: list[int] = []
    for num in nums:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    """k most frequent values, most frequent first. O(n log k)."""
    if k <= 0:
        return []
    counts = Counter(nums)
    # Heap keyed by count; ties broken by value for determinism.
    heap = [(count, value) for value, count in counts.items()]
    heapq.heapify(heap)
    # Keep only the k largest counts in a size-k min-heap.
    top: list[tuple[int, int]] = []
    for item in heap:
        heapq.heappush(top, item)
        if len(top) > k:
            heapq.heappop(top)
    return [value for _, value in sorted(top, reverse=True)]


def merge_k_sorted(lists: list[list[int]]) -> list[int]:
    """Merge k sorted lists. Heap of list heads: O(N log k)."""
    heap: list[tuple[int, int, int]] = []  # (value, list index, position)
    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(heap, (lst[0], i, 0))
    result: list[int] = []
    while heap:
        value, i, pos = heapq.heappop(heap)
        result.append(value)
        if pos + 1 < len(lists[i]):
            heapq.heappush(heap, (lists[i][pos + 1], i, pos + 1))
    return result


class MedianFinder:
    """Streaming median via two heaps: max-heap low, min-heap high.

    Invariant: every value in low <= every value in high, and
    len(low) is either len(high) or len(high) + 1. add O(log n),
    median O(1).
    """

    def __init__(self) -> None:
        self._low: list[int] = []   # negated values (max-heap)
        self._high: list[int] = []  # min-heap

    def add(self, num: int) -> None:
        heapq.heappush(self._low, -num)
        heapq.heappush(self._high, -heapq.heappop(self._low))
        if len(self._high) > len(self._low):
            heapq.heappush(self._low, -heapq.heappop(self._high))

    def median(self) -> float:
        if not self._low:
            raise ValueError("no values added")
        if len(self._low) > len(self._high):
            return float(-self._low[0])
        return (-self._low[0] + self._high[0]) / 2


def last_stone_weight(stones: list[int]) -> int:
    """Smash two heaviest stones until <=1 remains. Max-heap: O(n log n)."""
    heap = [-s for s in stones]
    heapq.heapify(heap)
    while len(heap) > 1:
        heaviest = -heapq.heappop(heap)
        second = -heapq.heappop(heap)
        if heaviest != second:
            heapq.heappush(heap, -(heaviest - second))
    return -heap[0] if heap else 0
