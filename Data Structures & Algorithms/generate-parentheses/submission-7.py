class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        def backtrack(curr, openN, closeN):
            if openN == n and closeN == n:
                res.append("".join(curr))
                return
            if openN < n:
                curr.append("(")
                backtrack(curr, openN + 1, closeN)
                curr.pop()

            if closeN < openN:
                curr.append(")")
                backtrack(curr, openN, closeN + 1)
                curr.pop()
            return
        
        backtrack([], 0, 0)

        return res