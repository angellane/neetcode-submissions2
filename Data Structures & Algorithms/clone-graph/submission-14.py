"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        #Extract the information from the original graph
        #Create new nodes based on that information, maybe recursively with a hashmap 
        #Explore a nodes neighbors aswell and append that information to our new nodes .neighbors list 

        nodeToCopy = {}

        def dfs(node):
            if node in nodeToCopy:
                return nodeToCopy[node]

            copy = Node(node.val)
            nodeToCopy[node] = copy
            
            for nei in node.neighbors:
                copy.neighbors.append(dfs(nei))
            
            return copy 
        
        return dfs(node) if node else None
        