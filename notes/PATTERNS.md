# Pattern recognition notes

Quick triggers for choosing a pattern before writing code.

- **Hash map** — "have I seen this / its complement before?" Pair sums,
  duplicates, frequency counts, prefix sums for subarray counts.
- **Two pointers** — sorted array, or comparing from both ends.
  Move the pointer that cannot improve the answer.
- **Sliding window** — contiguous subarray/substring with a condition
  (length, sum, distinct characters). Expand right, shrink left while
  the window is invalid.
- **Stack** — matching/nesting, or "next greater/smaller element"
  (monotonic stack: each index is pushed and popped once → O(n)).
- **Binary search** — sorted data, or a monotonic yes/no condition on
  the answer. Decide the invariant (what `left`/`right` guarantee)
  before coding the loop.
- **Trees** — DFS for path/depth/validation questions, BFS (queue)
  for level-by-level questions, BST ordering to prune a search.
- **Graphs** — BFS for shortest path in unweighted graphs, DFS for
  components/reachability, Kahn's algorithm for ordering with
  prerequisites, Dijkstra (heap) for non-negative weighted paths.
- **DP basics** — overlapping subproblems: define the state in one
  sentence, write the recurrence, then decide if only the last
  row/value needs to be kept.
- **Arrays/strings** — Kadane for max subarray, prefix/suffix for
  "everything except i", sort-then-sweep for intervals, KMP when a
  naive substring search would repeat comparisons.

## Complexity reminders

- Sorting first costs O(n log n) but often turns O(n^2) into O(n).
- A hash map trades O(n) space for O(1) average lookup.
- Recursion depth equals tree height / path length — state it.
