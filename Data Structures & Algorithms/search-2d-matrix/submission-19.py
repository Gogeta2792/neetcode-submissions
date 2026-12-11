class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top, bot = 0, len(matrix) - 1
        select_row = -1

        while top <= bot:
            mid = top + (bot - top) // 2
            if matrix[mid][0] <= target <= matrix[mid][-1]:
                select_row = mid
                break
            elif target < matrix[mid][0]:
                bot = mid - 1
            else:
                top = mid + 1
        
        if select_row == -1:
            return False

        row = matrix[select_row]
        left, right = 0, len(row) - 1

        while left <= right:
            mid = left + (right - left) // 2
            if target == row[mid]:
                return True
            elif target < row[mid]:
                right = mid - 1
            else:
                left = mid + 1
        
        return False