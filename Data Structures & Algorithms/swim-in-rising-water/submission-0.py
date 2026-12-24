class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()
        heap = [[grid[0][0], 0, 0]]
        while heap:
            t, r, c = heapq.heappop(heap)
            if r == ROWS - 1 and c == COLS - 1:
                return t

            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nr, nc = r + dr, c + dc

                if 0 <= nr < ROWS and 0 <= nc < COLS and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    heapq.heappush(heap, [max(t, grid[nr][nc]), nr, nc])
        