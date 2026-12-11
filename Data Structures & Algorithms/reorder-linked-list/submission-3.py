# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # split into first half, second half using fast and slow pointer
        # reverse the second half 
        # weave them together
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        second = slow.next
        slow.next = None 
        prev = None
        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt
        
        first = head
        second = prev
        while second:
            n1, n2 = first.next, second.next
            first.next = second 
            second.next = n1
            first, second = n1, n2 # remember to set back first and second 
        
           

