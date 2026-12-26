# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def rotateRight(self, head, k):
        """
        :type head: Optional[ListNode]
        :type k: int
        :rtype: Optional[ListNode]
        """
        if head is None or head.next is None or k == 0:
            return head
        temp = head
        l = 1
        while temp.next is not None:
            temp = temp.next
            l += 1
        temp.next = head
        k = k % l
        k = l - k - 1
        temp = head
        while k > 0:
            temp = temp.next
            k -= 1
        head = temp.next
        temp.next = None
        return head
