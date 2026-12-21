"""Graph patterns: BFS, DFS components, topological sort, Dijkstra."""

import heapq
from collections import deque


def bfs_shortest_path(graph: dict[int, list[int]], start: int, goal: int) -> int:
    """Edges in the shortest unweighted path, or -1. Time O(V + E)."""
    if start == goal:
        return 0
    seen = {start}
    queue = deque([(start, 0)])
    while queue:
        node, dist = queue.popleft()
        for neighbour in graph.get(node, []):
            if neighbour == goal:
                return dist + 1
            if neighbour not in seen:
                seen.add(neighbour)
                queue.append((neighbour, dist + 1))
    return -1


def count_components(n: int, edges: list[list[int]]) -> int:
    """Connected components in an undirected graph. Time O(V + E)."""
    graph: dict[int, list[int]] = {i: [] for i in range(n)}
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)
    seen: set[int] = set()
    components = 0
    for start in range(n):
        if start in seen:
            continue
        components += 1
        stack = [start]
        seen.add(start)
        while stack:
            node = stack.pop()
            for neighbour in graph[node]:
                if neighbour not in seen:
                    seen.add(neighbour)
                    stack.append(neighbour)
    return components


def topological_sort(n: int, edges: list[list[int]]) -> list[int]:
    """Kahn's algorithm; returns [] if the graph has a cycle. O(V + E)."""
    graph: dict[int, list[int]] = {i: [] for i in range(n)}
    indegree = [0] * n
    for a, b in edges:
        graph[a].append(b)
        indegree[b] += 1
    queue = deque(i for i in range(n) if indegree[i] == 0)
    order: list[int] = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in graph[node]:
            indegree[neighbour] -= 1
            if indegree[neighbour] == 0:
                queue.append(neighbour)
    return order if len(order) == n else []


def dijkstra(graph: dict[int, list[tuple[int, int]]], start: int) -> dict[int, int]:
    """Shortest distances from start (non-negative weights).
    Time O((V + E) log V), space O(V + E)."""
    dist = {start: 0}
    heap: list[tuple[int, int]] = [(0, start)]
    while heap:
        d, node = heapq.heappop(heap)
        if d > dist.get(node, float("inf")):
            continue
        for neighbour, weight in graph.get(node, []):
            new = d + weight
            if new < dist.get(neighbour, float("inf")):
                dist[neighbour] = new
                heapq.heappush(heap, (new, neighbour))
    return dist
