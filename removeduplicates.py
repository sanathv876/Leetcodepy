# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
         self.val = val
         self.next = next

from typing import Optional


class Solution:
    def deleteDuplicates(self, head: Optional[ListNode])->Optional[ListNode]:
        if head is None:
            return head
        prev = head
        temp = prev.next
        seen = {prev.val}
        while temp is not None:
            if temp.val not in seen:
                seen.add(temp.val)
                temp = temp.next
                prev = prev.next
            else:
                prev.next = temp.next
                temp = prev.next
        return head

a = ListNode(1,ListNode(2,ListNode(2,ListNode(3))))

s = Solution()
answer = s.deleteDuplicates(a)
temp = answer
while temp is not None:
    print(temp.val)
    temp = temp.next
























