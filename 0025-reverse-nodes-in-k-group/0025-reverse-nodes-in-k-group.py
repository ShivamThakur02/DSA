# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        dummy=ListNode(0,head)
        g_prev=dummy
        def getkth(node,k):
            while node and k>0:
                node=node.next
                k-=1
            return node
        while True:
            kth=getkth(g_prev,k)
            if not kth:
                break
            groupnext=kth.next
            prev,curr=kth.next,g_prev.next
            while curr!=groupnext:
                nxt=curr.next
                curr.next=prev
                prev=curr
                curr=nxt
            temp=g_prev.next
            g_prev.next=prev
            g_prev=temp
        return dummy.next