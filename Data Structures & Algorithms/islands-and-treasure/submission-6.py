class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        INF = 2 ** 31 - 1

        q = deque()
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    q.append((r,c))

        dirs = ((0, 1), (0, -1), (1, 0), (-1, 0))

        while q:
            for _ in range(len(q)):
                curr_r, curr_c = q.popleft()
                for dir_r, dir_c in dirs:
                    r, c = curr_r + dir_r, curr_c + dir_c
                    if (0 <= r < ROWS) and (0 <= c < COLS) and grid[r][c] == INF:
                        grid[r][c] = grid[curr_r][curr_c] + 1
                        q.append((r,c))

        return