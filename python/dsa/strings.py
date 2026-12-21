"""String patterns."""


def reverse_words(s: str) -> str:
    """Time O(n), space O(n)."""
    return " ".join(reversed(s.split()))


def longest_common_prefix(words: list[str]) -> str:
    """Vertical scanning. Time O(total chars compared), space O(1)."""
    if not words:
        return ""
    prefix = words[0]
    for word in words[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix


def roman_to_int(s: str) -> int:
    """Time O(n), space O(1)."""
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    for i, ch in enumerate(s):
        value = values[ch]
        if i + 1 < len(s) and value < values[s[i + 1]]:
            total -= value
        else:
            total += value
    return total


def find_substring(haystack: str, needle: str) -> int:
    """Knuth-Morris-Pratt search. Time O(n + m), space O(m)."""
    if not needle:
        return 0
    # Build longest-prefix-suffix table for the needle.
    lps = [0] * len(needle)
    length = 0
    i = 1
    while i < len(needle):
        if needle[i] == needle[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length:
            length = lps[length - 1]
        else:
            i += 1
    j = 0
    for i, ch in enumerate(haystack):
        while j and ch != needle[j]:
            j = lps[j - 1]
        if ch == needle[j]:
            j += 1
            if j == len(needle):
                return i - j + 1
    return -1


def longest_palindromic_substring(s: str) -> str:
    """Expand around centre. Time O(n^2), space O(1)."""
    if not s:
        return ""
    start = end = 0

    def expand(left: int, right: int) -> tuple[int, int]:
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return left + 1, right - 1

    for i in range(len(s)):
        for left, right in (expand(i, i), expand(i, i + 1)):
            if right - left > end - start:
                start, end = left, right
    return s[start : end + 1]


def compress_string(s: str) -> str:
    """Run-length encoding; returns the original if not shorter. O(n)."""
    if not s:
        return s
    parts: list[str] = []
    run = 1
    for i in range(1, len(s) + 1):
        if i < len(s) and s[i] == s[i - 1]:
            run += 1
        else:
            parts.append(s[i - 1] + str(run))
            run = 1
    compressed = "".join(parts)
    return compressed if len(compressed) < len(s) else s
