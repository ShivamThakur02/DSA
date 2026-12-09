# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        l3=ListNode(0)
        temp=l3
        c=0
        while l1 or l2:
            x=l1.val if l1 else 0
            y=l2.val if l2 else 0
            total=x+y+c
            c=total//10
            res=total%10
            temp.next=ListNode(res)
            if l1:
                l1=l1.next
            if l2:
                l2=l2.next
            temp=temp.next
        if c:
            temp.next=ListNode(c)
        return l3.next
            
            
            