class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS, COLS = len(matrix), len(matrix[0])
        top, bot = 0, ROWS - 1

        while top <= bot:
            mid = top + (bot - top) // 2

            if matrix[mid][0] <= target <= matrix[mid][COLS - 1]:
                ROW = matrix[mid]
                break
            elif matrix[mid][0] > target:
                bot = mid - 1
            else:
                top = mid + 1
        
        if not (top <= bot):
            return False

        l, r = 0, COLS - 1

        while l <= r:
            m = l + (r - l) // 2

            if ROW[m] == target:
                return True
            elif ROW[m] < target:
                l = m + 1
            else:
                r = m - 1
        
        return False