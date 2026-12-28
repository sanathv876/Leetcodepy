# Definition for singly-linked list.
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
         self.val = val
         self.next = next

class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        values = []
        while head is not None:
            values.append(head.val)
            head = head.next

        if self.checkPalindrome(values):
            return True
        else:
            return False




    def checkPalindrome(self,val_lst):
        i = 0
        j = len(val_lst)-1
        while i < j:
            if val_lst[i] != val_lst[j]:
                return False
            i+=1
            j-=1
        return True


a= ListNode(1,ListNode(2,ListNode(2,ListNode(1))))
b = ListNode(1,ListNode(2))

s = Solution()
print(s.isPalindrome(a))
print(s.isPalindrome(b))