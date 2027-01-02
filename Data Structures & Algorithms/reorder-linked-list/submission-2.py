# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        current = head
        pointer_list = []
        new_list = []
        
        while (current):
            pointer_list.append(current)
            current = current.next
        
        l = len(pointer_list)

        for i in range(l//2):
            front = pointer_list[i]
            end = pointer_list[l-i-1]
    
            new_list.append(front)
            new_list.append(end)

        if (l%2 == 1):
            new_list.append(pointer_list[l//2])

        current = head

        for i in range(1,l):
            current.next = new_list[i]
            current = current.next
        
        current.next = None


        




    