# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy=ListNode()
        dummy.next=head
        prev=dummy
        curr=head
        while n>0 and curr:
            curr=curr.next
            n-=1
        while curr:
            curr=curr.next
            prev=prev.next
        prev.next=prev.next.next
        return dummy.next