# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # bacially want us to remove the N-nth node?
        # where if n = 2
        # and list is [1,2,3,4,5]
        # where N = 5
        # the N-nth node = 5-2 = 3rd node using 0 index from start?
        # but we dont knwo num of nodes
        # we code use fast and slow pointer to find end index and index at which we hit slow
        # from there we need node before N-nths node as well as N-nth node 0 index

        if not head:
            return None

        slow = head
        fast = head
        s,N = 0,0
        while fast is not None and fast.next is not None:
            slow = slow.next
            s+=1
            fast = fast.next.next
            N+=2
        
        if fast:
            N+=1

        if N == 1 and n >=1:
            return None
        
        nth = N - n

        pre = nth - 1

        curr = head
        i = 0
        prev = None
        print('nth:',nth, 'pre:',pre)
        while curr:
            
            if i == pre:
                prev = curr
            if i == nth:
                temp = curr.next
                if not prev:
                    head = temp
                    return head
                prev.next = temp
                break
            curr = curr.next
            i+=1
            
        return head

        