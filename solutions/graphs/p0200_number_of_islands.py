"""200. Number of Islands — Medium.

Problem: https://leetcode.com/problems/number-of-islands/
Intuition: consider each land cell a graph vertex with edges to its
horizontal and vertical land neighbors. A scan starts a breadth-first
traversal only at a land cell not seen before. That traversal marks its
entire connected component, so each new start counts exactly one island.

Time: O(m * n), because every cell is scanned and each land cell is
queued at most once; each visit checks four neighbors.
Auxiliary space: O(m * n) for visited flags and the queue in the worst
case. The input grid is not modified.
"""
from collections import deque


class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        if not grid or not grid[0]:
            return 0

        rows, cols = len(grid), len(grid[0])
        visited = [bytearray(cols) for _ in range(rows)]
        islands = 0

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] != "1" or visited[row][col]:
                    continue

                islands += 1
                visited[row][col] = 1
                queue = deque([(row, col)])
                while queue:
                    r, c = queue.popleft()
                    for nr, nc in (
                        (r - 1, c), (r + 1, c),
                        (r, c - 1), (r, c + 1),
                    ):
                        if (
                            0 <= nr < rows
                            and 0 <= nc < cols
                            and grid[nr][nc] == "1"
                            and not visited[nr][nc]
                        ):
                            # Mark when enqueuing to avoid duplicate work.
                            visited[nr][nc] = 1
                            queue.append((nr, nc))

        return islands
