# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        ant = None
        i = head
        while i:
         v = i.next      
         i.next = ant    
         ant = i         
         i = v           
        return ant 
