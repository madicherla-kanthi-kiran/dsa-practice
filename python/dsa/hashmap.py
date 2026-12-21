"""Hash-map patterns: trade space for O(1) average lookup."""

from collections import Counter, defaultdict


def two_sum(nums: list[int], target: int) -> list[int]:
    """Indices of the pair summing to target, or []. Time O(n), space O(n)."""
    seen: dict[int, int] = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i
    return []


def group_anagrams(words: list[str]) -> list[list[str]]:
    """Group by sorted-letter key. Time O(n * k log k), space O(n * k)."""
    groups: dict[str, list[str]] = defaultdict(list)
    for word in words:
        groups["".join(sorted(word))].append(word)
    return list(groups.values())


def first_unique_char(s: str) -> int:
    """Index of first non-repeating character, or -1. Time O(n)."""
    counts = Counter(s)
    for i, ch in enumerate(s):
        if counts[ch] == 1:
            return i
    return -1


def contains_duplicate(nums: list[int]) -> bool:
    """Time O(n), space O(n)."""
    return len(set(nums)) != len(nums)


def subarray_sum_equals_k(nums: list[int], k: int) -> int:
    """Prefix sums + frequency map. Time O(n), space O(n)."""
    counts = {0: 1}
    prefix = total = 0
    for x in nums:
        prefix += x
        total += counts.get(prefix - k, 0)
        counts[prefix] = counts.get(prefix, 0) + 1
    return total
