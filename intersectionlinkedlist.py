# Definition for singly-linked list.
from typing import Optional

class ListNode:
     def __init__(self, x):
         self.val = x
         self.next = None

class Solution:
    def getIntersectionNode(self,headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        a_length = self.getLength(headA)
        b_length = self.getLength(headB)
        diff = abs(a_length - b_length)
        if diff != 0:
            bigger_list =  headA if a_length > b_length else headB
            smaller_list = headA if a_length < b_length else headB
            big_head = bigger_list
            small_head = smaller_list
        else:
            big_head = headB
            small_head = headA
        while diff > 0:
            big_head = big_head.next
            diff -= 1

        while small_head != big_head:
            small_head = small_head.next
            big_head = big_head.next


        return small_head






    def getLength(self,head):
        count = 0
        while head:
            count += 1
            head = head.next
        return count



listC = ListNode(4)
listC.next = ListNode(5)
listC.next.next = ListNode(4)

listA = ListNode(2)
listA.next = ListNode(2)
listA.next.next = listC


listB = ListNode(2)
listB.next = ListNode(2)
listB.next.next = listC

print(Solution().getIntersectionNode(listA, listB).val)
