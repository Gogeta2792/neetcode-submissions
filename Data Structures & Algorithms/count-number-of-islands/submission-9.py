class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        islands = 0
        visit = set()

        def dfs(r, c):
            if not (0 <= r < ROWS) or not (0 <= c < COLS) or (r, c) in visit or grid[r][c] != "1":
                return
            
            grid[r][c] = "0"

            visit.add((r, c))
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)
            visit.remove((r, c))

            return

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    islands += 1
                    dfs(r, c)
        
        return islands