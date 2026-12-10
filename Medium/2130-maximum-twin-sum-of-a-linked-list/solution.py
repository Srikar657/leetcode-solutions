# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def pairSum(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: int
        """
        maxs=0
        s=head
        f=head.next
        while f and f.next:
            s=s.next
            f=f.next.next
        curr=s.next
        s.next=None
        prev=None
        while curr:
            nxt=curr.next
            curr.next=prev
            prev=curr
            curr=nxt
        temp=head
        maxs=0
        while prev:
            maxs=max(maxs,temp.val+prev.val)
            prev=prev.next
            temp=temp.next
        return maxs

        
