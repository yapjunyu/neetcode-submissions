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
        head = dummy
        current = 0
        while head: 
            if count - n == current:
                head.next = head.next.next
                break
            current += 1
            head = head.next
        return dummy.next
        
        