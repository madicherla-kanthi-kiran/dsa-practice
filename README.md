# DSA Practice — Madicherla Kanthi Kiran

[![CI](https://github.com/madicherla-kanthi-kiran/dsa-practice/actions/workflows/ci.yml/badge.svg)](https://github.com/madicherla-kanthi-kiran/dsa-practice/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
A growing, tested practice repository for data structures and algorithms,
organised by pattern instead of by random problem number. Every solution
here is implemented in this repo and covered by a test that runs in CI.

## Honest count

- **75 distinct problems** are implemented and tested in Python in this repo.
- **15 of those problems** are also implemented in C++ (90 implementations total).
- My LeetCode profile showed **14 solved** when this repo was started
  (December 2026). This repo is my structured practice and revision system
  for growing that number — it is not a claim of 250+ LeetCode solves.
  The count above only ever reflects code actually present and passing tests.

## Patterns covered

| Pattern | Problems | Python module |
| --- | ---: | --- |
| Arrays | 6 | `python/dsa/arrays.py` |
| Strings | 6 | `python/dsa/strings.py` |
| Hash map | 5 | `python/dsa/hashmap.py` |
| Two pointers | 5 | `python/dsa/two_pointers.py` |
| Sliding window | 5 | `python/dsa/sliding_window.py` |
| Stack (incl. monotonic) | 4 | `python/dsa/stack.py` |
| Binary search | 5 | `python/dsa/binary_search.py` |
| Trees (DFS / BFS / BST) | 5 | `python/dsa/trees.py` |
| Graphs (BFS / DFS / topo / Dijkstra) | 4 | `python/dsa/graphs.py` |
| DP basics | 5 | `python/dsa/dp.py` |
| Heap / priority queue | 5 | `python/dsa/heap.py` |
| Linked list | 5 | `python/dsa/linked_list.py` |
| Backtracking | 5 | `python/dsa/backtracking.py` |
| Greedy | 5 | `python/dsa/greedy.py` |
| Bits / matrix | 5 | `python/dsa/bits_matrix.py` |
| **Total** | **75** | |

C++ versions of 15 core problems live in `cpp/` (arrays/hash map,
sliding window/stack, binary search/two pointers, DP/intervals,
backtracking/greedy/bits),
each file carrying its own `assert`-based tests in `main()`.

## How I practise with this repo

1. **Pattern first.** Before coding, name the pattern and why it fits
   (sorted input → two pointers / binary search; "longest/shortest
   subarray" → sliding window; pair/complement lookup → hash map).
2. **Complexity before code.** Every function states its time and space
   complexity in its docstring/comment. If I cannot justify it, I do not
   move on.
3. **Edge cases in tests.** Each problem has tests for the normal case
   plus at least one edge case (empty input, duplicates, negative
   numbers, no-solution case).
4. **Re-solve from memory.** Revision means deleting the solution body
   and rewriting it from the pattern notes in `notes/PATTERNS.md`,
   then running the tests — not re-reading the answer.
5. **Grow by pattern.** New problems are added to the matching module
   with tests, and the count in this README is updated to match the
   code exactly.

## Run the tests

```bash
./run_tests.sh
```

This runs the Python unit tests (`unittest`, no dependencies) and
compiles and runs every C++ file with `g++ -std=c++17 -Wall -Wextra`.
The same checks run in GitHub Actions (`.github/workflows/ci.yml`).

## Layout

```text
python/dsa/     one module per pattern, complexity noted per function
python/tests/   unittest suites grouped by pattern family
cpp/            C++17 implementations with assert tests in main()
notes/          pattern recognition notes for revision
```
