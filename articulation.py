"""Articulation Points & Bridges — DFS-based O(V+E)."""
from collections import defaultdict

def find_ap_and_bridges(graph, n):
    visited = [False] * n
    disc = [0] * n
    low = [0] * n
    parent = [-1] * n
    ap = set()
    bridges = []
    timer = [0]
    def dfs(u):
        visited[u] = True
        disc[u] = low[u] = timer[0]
        timer[0] += 1
        children = 0
        for v in graph.get(u, []):
            if not visited[v]:
                children += 1
                parent[v] = u
                dfs(v)
                low[u] = min(low[u], low[v])
                if parent[u] == -1 and children > 1: ap.add(u)
                if parent[u] != -1 and low[v] >= disc[u]: ap.add(u)
                if low[v] > disc[u]: bridges.append((u, v))
            elif v != parent[u]:
                low[u] = min(low[u], disc[v])
    for i in range(n):
        if not visited[i]: dfs(i)
    return ap, bridges

if __name__ == "__main__":
    g = {0:[1,2], 1:[0,2], 2:[0,1,3], 3:[2,4], 4:[3]}
    ap, bridges = find_ap_and_bridges(g, 5)
    print(f"Articulation points: {ap}")
    print(f"Bridges: {bridges}")
    assert 2 in ap and 3 in ap
    assert len(bridges) == 2
    print("All tests passed!")
