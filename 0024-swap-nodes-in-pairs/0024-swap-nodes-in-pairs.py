# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy=ListNode(0)
        dummy.next=head
        prev=dummy
        while prev.next and prev.next.next:
            i=prev.next
            j=i.next
            temp=j.next

            prev.next=j
            j.next=i
            i.next=temp
            prev=i
        return dummy.next
        