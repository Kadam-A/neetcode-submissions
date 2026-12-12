# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # every node deeper we go we add a 0 to th esolution btwn two does
        # at pos 0: we add no trailing 0
        # pos 1: 1 trailing 0, 
        # pos 2: 2 trailing 0 after sum of 2 nodes
        # and we add sum of two nodes as we go through
        # if one of the nodes are empty we just use a val of 0 in replaement for node value
        count = 0
        total = 0
        while l1 or l2:
            a,b = 0,0

            if l1:
                a = l1.val
                l1 = l1.next
            if l2:
                b = l2.val
                l2 = l2.next

            total += (a + b) * (10 ** count)
            count+=1

        sol = str(total)
        sol = sol[::-1]
        head = None
        curr = None
        for i,c in enumerate(sol):
            print(c)
            if i == 0:
                head = ListNode(int(c))
                curr = head
            else:
                curr.next = ListNode(c)
                curr = curr.next
        curr.next = None
        return head




        