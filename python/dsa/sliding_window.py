"""Sliding-window patterns: maintain a valid window in O(n)."""

from collections import Counter


def max_sum_subarray_k(nums: list[int], k: int) -> int:
    """Fixed-size window. Time O(n), space O(1)."""
    if k <= 0 or k > len(nums):
        raise ValueError("k must be between 1 and len(nums)")
    window = sum(nums[:k])
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]
        best = max(best, window)
    return best


def longest_substring_without_repeat(s: str) -> int:
    """Last-seen index map. Time O(n), space O(min(n, alphabet))."""
    last: dict[str, int] = {}
    left = best = 0
    for right, ch in enumerate(s):
        if ch in last and last[ch] >= left:
            left = last[ch] + 1
        last[ch] = right
        best = max(best, right - left + 1)
    return best


def min_subarray_len(target: int, nums: list[int]) -> int:
    """Shortest subarray with sum >= target (positive nums). O(n)."""
    left = total = 0
    best = len(nums) + 1
    for right, x in enumerate(nums):
        total += x
        while total >= target:
            best = min(best, right - left + 1)
            total -= nums[left]
            left += 1
    return 0 if best == len(nums) + 1 else best


def find_anagrams(s: str, p: str) -> list[int]:
    """Start indices of anagrams of p in s. Time O(n), space O(alphabet)."""
    if len(p) > len(s):
        return []
    need, window = Counter(p), Counter(s[: len(p)])
    result = [0] if window == need else []
    for i in range(len(p), len(s)):
        window[s[i]] += 1
        leaving = s[i - len(p)]
        window[leaving] -= 1
        if window[leaving] == 0:
            del window[leaving]
        if window == need:
            result.append(i - len(p) + 1)
    return result


def longest_repeating_char_replacement(s: str, k: int) -> int:
    """Window valid while (size - max frequency) <= k. Time O(n)."""
    counts: Counter[str] = Counter()
    left = best = max_freq = 0
    for right, ch in enumerate(s):
        counts[ch] += 1
        max_freq = max(max_freq, counts[ch])
        while (right - left + 1) - max_freq > k:
            counts[s[left]] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best
