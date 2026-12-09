# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head == []:
            return []

        
        c = head
        p = None
        while head is not None:
            c = c.next
            head.next = p
            p = head
            head = c
        
        return p
        



        
        