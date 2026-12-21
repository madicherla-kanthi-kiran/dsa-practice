"""Array patterns. Each function notes time / space complexity."""


def max_subarray(nums: list[int]) -> int:
    """Kadane's algorithm. Time O(n), space O(1)."""
    if not nums:
        raise ValueError("nums must not be empty")
    best = current = nums[0]
    for x in nums[1:]:
        current = max(x, current + x)
        best = max(best, current)
    return best


def product_except_self(nums: list[int]) -> list[int]:
    """Prefix/suffix products, no division. Time O(n), space O(1) extra."""
    result = [1] * len(nums)
    prefix = 1
    for i, x in enumerate(nums):
        result[i] = prefix
        prefix *= x
    suffix = 1
    for i in range(len(nums) - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]
    return result


def rotate(nums: list[int], k: int) -> list[int]:
    """Rotate right by k, returning a new list. Time O(n), space O(n)."""
    if not nums:
        return []
    k %= len(nums)
    return nums[-k:] + nums[:-k] if k else list(nums)


def move_zeroes(nums: list[int]) -> list[int]:
    """Stable partition, returning a new list. Time O(n), space O(n)."""
    non_zero = [x for x in nums if x != 0]
    return non_zero + [0] * (len(nums) - len(non_zero))


def missing_number(nums: list[int]) -> int:
    """One value in [0..n] is missing. Time O(n), space O(1)."""
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)


def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    """Sort then sweep. Time O(n log n), space O(n)."""
    if not intervals:
        return []
    ordered = sorted(intervals)
    merged = [list(ordered[0])]
    for start, end in ordered[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged
