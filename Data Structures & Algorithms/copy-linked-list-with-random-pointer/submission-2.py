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
        test = {}
        temp = head
        while temp:
            curr = Node(temp.val)
            test[temp] = curr
            temp = temp.next #test is essentially going to be used for us to know the length of the list 
        temp = head
        
        while temp:
            test[temp].next = test[temp.next] if temp.next else None
            test[temp].random = test[temp.random] if temp.random else None
            temp = temp.next

        return test[head] if head else None


        
        

        



        