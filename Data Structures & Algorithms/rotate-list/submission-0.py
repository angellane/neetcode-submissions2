# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        cur = None
        def rotation(head ,k):
            while k:
                if not head.next:
                    return head
                    
                dummy = ListNode()
                dummy.next = head

                prev = None
                cur = head
                while cur.next:
                    prev = cur #2nd last node 
                    cur = cur.next #Last element in the list

                cur.next = head
                prev.next = None
                head = cur
                k -= 1 
                return head

        for i in range(k):
            head = rotation(head, k)
        return head
        # would need some function that could handle 1 rotation, then you call this function k times and then return the list 
        