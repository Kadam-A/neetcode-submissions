# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        vals = []
        prev = None
        curr = head
        if not head:
            return head
        after = head.next

        while after != None:
            curr.next = prev
            temp = after.next
            prev = curr
            curr = after
            after = temp

        head = curr
        head.next = prev

        return head
        