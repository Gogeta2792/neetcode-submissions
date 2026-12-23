class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        res = []
        ROWS, COLS = len(matrix), len(matrix[0])

        top, bot = 0, ROWS - 1
        left, right = 0, COLS - 1
        i, j = 0, 0
        direction = "right"

        while len(res) < (ROWS * COLS):
            res.append(matrix[i][j])

            match direction:
                case "right":
                    if j < right:
                        j += 1
                    else:
                        i += 1
                        direction = "down"
                        top += 1
                
                case "down":
                    if i < bot:
                        i += 1
                    else:
                        j -= 1
                        direction = "left"
                        right -= 1
                
                case "left":
                    if j > left:
                        j -= 1
                    else:
                        i -= 1
                        direction = "up"
                        bot -= 1

                case "up":
                    if i > top:
                        i -= 1
                    else:
                        j += 1
                        direction = "right"
                        left += 1
        
        return res