"""Binary-search patterns. All run in O(log n) time, O(1) space."""


def binary_search(nums: list[int], target: int) -> int:
    """Index of target in a sorted list, or -1."""
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def search_insert(nums: list[int], target: int) -> int:
    """Leftmost position where target could be inserted, keeping order."""
    left, right = 0, len(nums)
    while left < right:
        mid = (left + right) // 2
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid
    return left


def first_last_position(nums: list[int], target: int) -> list[int]:
    """[first, last] index of target in a sorted list, or [-1, -1]."""
    first = search_insert(nums, target)
    if first == len(nums) or nums[first] != target:
        return [-1, -1]
    return [first, search_insert(nums, target + 1) - 1]


def rotated_search(nums: list[int], target: int) -> int:
    """Search a rotated sorted list with distinct values."""
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        if nums[left] <= nums[mid]:  # left half is sorted
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:  # right half is sorted
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    return -1


def min_in_rotated(nums: list[int]) -> int:
    """Minimum of a rotated sorted list with distinct values."""
    left, right = 0, len(nums) - 1
    while left < right:
        mid = (left + right) // 2
        if nums[mid] > nums[right]:
            left = mid + 1
        else:
            right = mid
    return nums[left]
