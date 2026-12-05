# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        list3=ListNode()
        head=list3
        while list1 and list2:
            if list1.val<list2.val:
                head.next=list1
                head=head.next
                list1=list1.next
            else:
                head.next=list2
                head=head.next
                list2=list2.next
        while list1 and not list2:
            head.next=list1
            head=head.next
            list1=list1.next
        while list2 and not list1:
            head.next=list2
            head=head.next
            list2=list2.next
        return list3.next