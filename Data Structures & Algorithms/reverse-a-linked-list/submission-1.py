# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if (head == None):
            return None
        curr = head
        nxt = curr.next
        curr.next = None
        while (nxt):
            n = nxt.next
            nxt.next = curr

            curr = nxt
            nxt = n

        return curr

             


