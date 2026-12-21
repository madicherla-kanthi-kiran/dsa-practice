"""Stack patterns, including a monotonic stack."""


def valid_parentheses(s: str) -> bool:
    """Time O(n), space O(n)."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack


class MinStack:
    """Stack with O(1) push/pop/top/min via a parallel minima stack."""

    def __init__(self) -> None:
        self._values: list[int] = []
        self._mins: list[int] = []

    def push(self, value: int) -> None:
        self._values.append(value)
        self._mins.append(value if not self._mins else min(value, self._mins[-1]))

    def pop(self) -> int:
        self._mins.pop()
        return self._values.pop()

    def top(self) -> int:
        return self._values[-1]

    def get_min(self) -> int:
        return self._mins[-1]


def daily_temperatures(temps: list[int]) -> list[int]:
    """Days until a warmer temperature. Monotonic stack, O(n)."""
    result = [0] * len(temps)
    stack: list[int] = []  # indices with decreasing temperatures
    for i, temp in enumerate(temps):
        while stack and temps[stack[-1]] < temp:
            j = stack.pop()
            result[j] = i - j
        stack.append(i)
    return result


def eval_rpn(tokens: list[str]) -> int:
    """Reverse Polish notation; division truncates toward zero. O(n)."""
    stack: list[int] = []
    for token in tokens:
        if token in "+-*/":
            b, a = stack.pop(), stack.pop()
            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            else:
                stack.append(int(a / b))
        else:
            stack.append(int(token))
    return stack[0]
