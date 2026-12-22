# Mock interview set — DSA + core + project

How to use: answer out loud in 2 minutes each. For coding, name the
pattern first, state complexity, list edge cases, then code.
Answers here are pointers for revision, not scripts to memorise.

## DSA round (pattern → key idea → trap)

1. Two numbers summing to target, unsorted. → Hash map of complements.
   Trap: using the same element twice.
2. Longest substring without repeating characters. → Sliding window +
   last-seen index. Trap: shrinking one step instead of jumping left.
3. Merge overlapping intervals. → Sort by start, sweep. Trap: forgetting
   the sort makes it O(n^2).
4. K-th largest in a stream. → Size-k min-heap. Trap: max-heap of all
   elements is O(n) space and slower per insert.
5. Detect a cycle in a linked list. → Fast/slow pointers. Trap: null
   checks before `fast->next->next`.
6. Level-order traversal. → BFS queue, snapshot level size first.
   Trap: mixing levels in one list.
7. Course order with prerequisites. → Topological sort (Kahn).
   Trap: not detecting the cycle case (answer impossible).
8. Coin change, fewest coins. → DP over amounts. Trap: greedy fails
   (coins 1,3,4 amount 6).
9. All subsets. → Backtracking choose/undo, or bitmask 0..2^n-1.
   Trap: adding the same list object instead of a copy.
10. Jump game, minimum jumps. → Greedy farthest reach per level.
    Trap: DP O(n^2) when O(n) exists; unreachable case.
11. Single number, others twice. → XOR cancels pairs. Trap: sorting
    works but is O(n log n) with a better answer available.
12. Rotate matrix 90 degrees. → Transpose, reverse rows. Trap: trying
    to rotate cell-by-cell without a cycle plan.
13. Search in rotated sorted array. → Binary search, one half is always
    sorted. Trap: duplicates break the half test.
14. Daily temperatures (next warmer day). → Monotonic decreasing stack
    of indices. Trap: storing values instead of indices.
15. Word search in a grid. → DFS + visited mark, restore after.
    Trap: forgetting to unmark, so later paths fail wrongly.

## Complexity questions

16. Why is hash-map lookup O(1) average but O(n) worst case?
    (Collisions; good hash + resizing keeps load factor low.)
17. When is O(n log n) sorting worth it before an O(n) scan?
    (When it replaces an O(n^2) pair check or enables two pointers.)
18. Recursion space for DFS on a balanced tree vs a skewed tree?
    (O(log n) vs O(n) — depth equals height.)
19. Heap push/pop cost and why a heap beats sorting for top-k
    streaming data. (O(log k) per item, O(k) space, no full sort.)
20. What does amortised O(1) mean? (Dynamic array doubling: rare O(n)
    copy spread over n cheap appends.)

## Core subjects (30-second answers)

21. Process vs thread. (Separate memory vs shared memory; threads
    cheaper, need synchronisation.)
22. What is a deadlock? Four conditions? (Mutual exclusion, hold and
    wait, no preemption, circular wait.)
23. SQL vs NoSQL — when each? (Relations/transactions vs flexible
    schema/horizontal scale.)
24. Index in a database — benefit and cost. (Faster reads via B-tree;
    slower writes, extra space.)
25. TCP vs UDP. (Reliable ordered stream vs fast datagrams; video/DNS.)
26. What happens when you type a URL and press Enter? (DNS, TCP/TLS,
    HTTP request, server response, rendering.)
27. OOP: encapsulation, inheritance, polymorphism, abstraction —
    one real example each.
28. REST principles. (Stateless, resources as URLs, HTTP verbs,
    status codes.)

## Project questions (answer from your own repos)

29. Pick one flagship: problem, architecture, your hardest bug,
    how tests caught it, what you would change at 10x users.
30. How do you evaluate your RAG/agent system? (Recall/MRR on a fixed
    set, unsupported-claim flagging, regression tests in CI.)
31. How does your CI/CD work end to end? (Push → tests → build →
    deploy; rollback plan.)
32. Where does your system fail today, honestly? (Name a real limit
    and the next fix — interviewers trust this more than perfection.)

## HR / closing

33. Tell me about yourself. (60 seconds: degree 2027, AI/quantum focus,
    2 proof points with numbers you can defend, what you want next.)
34. Why this company? (One specific product/team fact + your matching
    project. No generic praise.)
35. Questions for them: team, mentorship, intern-to-full-time path,
    what success in 6 months looks like.

## Scoring yourself

- Pattern named in under 30 seconds: pass.
- Complexity stated before coding: pass.
- Edge cases listed (empty, duplicates, negatives, no-solution): pass.
- Code runs on first or second try: pass.
- 3 of 4 = ready for that pattern. Re-drill the rest from
  `notes/PATTERNS.md`, then re-solve from memory with tests.
