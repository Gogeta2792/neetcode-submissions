# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        min_start, max_start = float("-inf"), float("inf")

        def dfs(node, min_val, max_val):
            if not node:
                return True
            if node.val >= max_val or node.val <= min_val:
                return False
            return dfs(node.left, min_val, node.val) and dfs(node.right, node.val, max_val)
        
        return dfs(root, min_start, max_start)