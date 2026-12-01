class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_hash = defaultdict(set)
        col_hash = defaultdict(set)
        box_hash = defaultdict(set)

        ROWS, COLS = len(board), len(board[0])

        for r in range(ROWS):
            for c in range(COLS):
                val = board[r][c]
                
                if val == ".":
                    continue

                if val in row_hash[r] or val in col_hash[c] or val in box_hash[(r // 3, c // 3)]:
                    return False
                
                row_hash[r].add(val)
                col_hash[c].add(val)
                box_hash[(r // 3, c // 3)].add(val)

        return True