#!/usr/bin/env python3
"""Minimal grid-based path-planning utility."""
from heapq import heappush, heappop


def astar(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    open_set = [(0, start)]
    came_from = {}
    cost = {start: 0}

    def heuristic(a, b):
        return abs(a[0]-b[0]) + abs(a[1]-b[1])

    while open_set:
        _, current = heappop(open_set)
        if current == goal:
            path = [current]
            while current in came_from:
                current = came_from[current]
                path.append(current)
            return path[::-1]

        r, c = current
        for nr, nc in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)):
            if not (0 <= nr < rows and 0 <= nc < cols) or grid[nr][nc]:
                continue
            nxt = (nr, nc)
            new_cost = cost[current] + 1
            if nxt not in cost or new_cost < cost[nxt]:
                cost[nxt] = new_cost
                heappush(open_set, (new_cost + heuristic(nxt, goal), nxt))
                came_from[nxt] = current
    return []


if __name__ == "__main__":
    print("A* utility loaded.")
