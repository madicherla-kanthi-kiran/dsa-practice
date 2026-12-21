"""Two-pointer patterns on sorted / symmetric data."""


def is_palindrome(s: str) -> bool:
    """Alphanumeric, case-insensitive. Time O(n), space O(1)."""
    left, right = 0, len(s) - 1
    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True


def two_sum_sorted(nums: list[int], target: int) -> list[int]:
    """1-based indices, or []. Time O(n), space O(1)."""
    left, right = 0, len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return [left + 1, right + 1]
        if total < target:
            left += 1
        else:
            right -= 1
    return []


def three_sum(nums: list[int]) -> list[list[int]]:
    """Unique triplets summing to zero. Time O(n^2), space O(n) for sort."""
    nums = sorted(nums)
    result: list[list[int]] = []
    for i in range(len(nums) - 2):
        if i and nums[i] == nums[i - 1]:
            continue
        left, right = i + 1, len(nums) - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total == 0:
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1
            elif total < 0:
                left += 1
            else:
                right -= 1
    return result


def container_with_most_water(height: list[int]) -> int:
    """Move the shorter wall inward. Time O(n), space O(1)."""
    left, right, best = 0, len(height) - 1, 0
    while left < right:
        best = max(best, min(height[left], height[right]) * (right - left))
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return best


def remove_duplicates_sorted(nums: list[int]) -> tuple[int, list[int]]:
    """Return (unique count, unique prefix). Time O(n), space O(n)."""
    if not nums:
        return 0, []
    unique = [nums[0]]
    for x in nums[1:]:
        if x != unique[-1]:
            unique.append(x)
    return len(unique), unique
