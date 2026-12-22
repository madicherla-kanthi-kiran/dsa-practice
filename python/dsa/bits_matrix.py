"""Bit manipulation and matrix traversal patterns."""


def single_number(nums: list[int]) -> int:
    """Value appearing once while others appear twice. XOR: O(n), O(1)."""
    result = 0
    for value in nums:
        result ^= value
    return result


def hamming_weight(n: int) -> int:
    """Count set bits in a non-negative integer. O(set bits), O(1)."""
    count = 0
    while n:
        n &= n - 1  # clears the lowest set bit
        count += 1
    return count


def counting_bits(n: int) -> list[int]:
    """Set-bit count for every value 0..n. O(n), O(n) output."""
    counts = [0] * (n + 1)
    for value in range(1, n + 1):
        counts[value] = counts[value >> 1] + (value & 1)
    return counts


def spiral_order(matrix: list[list[int]]) -> list[int]:
    """Matrix values in clockwise spiral order. O(rows*cols), O(1) extra."""
    if not matrix or not matrix[0]:
        return []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    result: list[int] = []
    while top <= bottom and left <= right:
        result.extend(matrix[top][left : right + 1])
        top += 1
        for row in range(top, bottom + 1):
            result.append(matrix[row][right])
        right -= 1
        if top <= bottom:
            result.extend(reversed(matrix[bottom][left : right + 1]))
            bottom -= 1
        if left <= right:
            for row in range(bottom, top - 1, -1):
                result.append(matrix[row][left])
            left += 1
    return result


def rotate_matrix(matrix: list[list[int]]) -> list[list[int]]:
    """Rotate square matrix 90 degrees clockwise in place; return it.

    Transpose then reverse each row. O(n^2), O(1) extra.
    """
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for row in matrix:
        row.reverse()
    return matrix
