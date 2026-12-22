class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        INF = 2 ** 31 - 1
        q = deque()

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    q.append((r,c))
        
        dirs = ((0,1), (0,-1), (1,0), (-1,0))
        while q:
            curr_r, curr_c = q.popleft()
            for dir_r, dir_c in dirs:
                r, c = curr_r + dir_r, curr_c + dir_c
                if not (0 <= r < ROWS) or not (0 <= c < COLS) or grid[r][c] == -1 or grid[r][c] != INF:
                    continue
                q.append((r,c))
                grid[r][c] = grid[curr_r][curr_c] + 1
        
        return