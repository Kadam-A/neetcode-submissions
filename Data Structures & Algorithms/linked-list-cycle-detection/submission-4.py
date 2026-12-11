# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        # for this type of problem we can use fast and slow pointers
        # as floyed detection algorithm should solve this

        if head == None or head.next == None:
            return False

        slow = head
        fast = head.next.next

        while fast != None:
            if slow == fast:
                return True
            slow = slow.next
            if fast.next == None:
                return False
            else:
                fast = fast.next.next

        return False