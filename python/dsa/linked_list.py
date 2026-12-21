"""Singly linked-list patterns (dummy head, fast/slow pointers)."""

from __future__ import annotations


class ListNode:
    __slots__ = ("val", "next")

    def __init__(self, val: int = 0, nxt: "ListNode | None" = None) -> None:
        self.val = val
        self.next = nxt


def from_list(values: list[int]) -> ListNode | None:
    """Build a linked list from a Python list. O(n)."""
    dummy = ListNode()
    tail = dummy
    for value in values:
        tail.next = ListNode(value)
        tail = tail.next
    return dummy.next


def to_list(head: ListNode | None) -> list[int]:
    """Flatten a linked list to a Python list. O(n)."""
    result: list[int] = []
    node = head
    while node is not None:
        result.append(node.val)
        node = node.next
    return result


def reverse_list(head: ListNode | None) -> ListNode | None:
    """Reverse in place. O(n) time, O(1) space."""
    prev: ListNode | None = None
    node = head
    while node is not None:
        nxt = node.next
        node.next = prev
        prev = node
        node = nxt
    return prev


def merge_two_sorted(
    a: ListNode | None, b: ListNode | None
) -> ListNode | None:
    """Merge two sorted lists with a dummy head. O(n + m), O(1) extra."""
    dummy = ListNode()
    tail = dummy
    while a is not None and b is not None:
        if a.val <= b.val:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a if a is not None else b
    return dummy.next


def has_cycle(head: ListNode | None) -> bool:
    """Floyd's tortoise and hare. O(n) time, O(1) space."""
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next  # type: ignore[union-attr]
        fast = fast.next.next
        if slow is fast:
            return True
    return False


def middle_node(head: ListNode | None) -> ListNode | None:
    """Second middle node for even length. Fast/slow: O(n), O(1) space."""
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next  # type: ignore[union-attr]
        fast = fast.next.next
    return slow


def remove_nth_from_end(head: ListNode | None, n: int) -> ListNode | None:
    """Remove n-th node from the end in one pass. O(n), O(1) space."""
    if n <= 0:
        raise ValueError("n must be positive")
    dummy = ListNode(0, head)
    fast: ListNode | None = dummy
    for _ in range(n + 1):
        if fast is None:
            raise ValueError("n larger than list length")
        fast = fast.next
    slow = dummy
    while fast is not None:
        fast = fast.next
        slow = slow.next  # type: ignore[union-attr]
    if slow.next is not None:
        slow.next = slow.next.next
    return dummy.next
