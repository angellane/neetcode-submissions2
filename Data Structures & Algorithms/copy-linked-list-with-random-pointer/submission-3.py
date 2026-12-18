"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        #hashmap mapping original to copy so we can easily access the information
        origToCopy = {}
        dummy = head
        while dummy:
            node = Node(dummy.val)
            origToCopy[dummy] = node
            dummy = dummy.next

        dummy = head
        while dummy: #this is where we link up the information together, like copy and random
            origToCopy[dummy].next = origToCopy[dummy.next] if dummy.next else None
            origToCopy[dummy].random = origToCopy[dummy.random] if dummy.random else None
            dummy = dummy.next

        return origToCopy[head] if head else None

        