#Given the head of a singly linked list, reverse the list, and return the reversed list.


# Definition for singly-linked list.
class ListNode:
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next


class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        if head is None:
            return None
        if head.next is None:
            return head


        ll = []
        while head:
            ll.append(head.val)
            head = head.next

        ll.reverse()
        rhead = ListNode(ll[0],ListNode(ll[1]))
        temp = rhead
        rll = [ll[0],ll[1]]
        for i in range(2,len(ll)):
            rll.append(ll[i])
            temp.next = ListNode(ll[i-1],ListNode(ll[i]))
            temp = temp.next


        return rhead



#head = ListNode(1,ListNode(2,ListNode(3,ListNode(4,ListNode(5)))))
head2 = ListNode(1,ListNode(2))
reversed = Solution().reverseList(head2)
r2 = Solution().reverseList(head2)
temp = r2
while temp:
    print(temp.val)
    temp = temp.next
