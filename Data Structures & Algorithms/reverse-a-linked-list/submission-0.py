# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        l = []
        
        currentHead = head
        while (currentHead):
            l.append(currentHead.val)
            currentHead = currentHead.next
        
        l.reverse()

        newHead = ListNode(l[0]) if len(l) != 0 else None
        currentHead = newHead

        for val in l[1:]:
            currentHead.next = ListNode(val)
            currentHead = currentHead.next

        return newHead
