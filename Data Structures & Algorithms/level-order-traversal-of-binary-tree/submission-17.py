# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right



#BFS, move through list counting levels and moving values from nodes that are on the same level to the same list 
#



class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        q = deque([root])
        res = defaultdict(list)
        level = 0

        while q:
            for i in range(len(q)):
                node = q.popleft()
                if node:
                    res[level].append(node.val)
                    q.append(node.left)
                    q.append(node.right)
            level += 1


        return list(res.values())




