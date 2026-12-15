# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        #BFS can also be used for this problem, will attempt after 
        res = root.val

        def dfs(node):
            nonlocal res
            #i want to go through everything and appending the max path to res and then return the sum of res
            if not node:
                return 0
            left = dfs(node.left)
            right = dfs(node.right)
            leftMax = max(left, 0)
            rightMax = max(0, right)
            res = max(res, node.val + leftMax + rightMax)
            
            return node.val + max(leftMax, rightMax)


        dfs(root)
        return res
        