# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        count = 0
        temp = head
        while temp:
            count += 1
            temp = temp.next

        dummy = ListNode(0, head)
        curr = dummy
        for _ in range(count - n):
            curr = curr.next
        curr.next = curr.next.next
        return dummy.next
        
        