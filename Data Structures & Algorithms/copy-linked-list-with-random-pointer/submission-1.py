"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # each node has a value
        # next node
        # random node

        # the brute force approach would be
        # for each node object i create i look in corectspondoing ndoe order
        # then i set sam vals for each,
        # set same val for random and for next,
        # then traverse to next node and repeat process until next node is null and random nodes will be poulated themselves
        # for each random node i will see if it exists in set if not create and add ot set
        # if i come across it again i will link to it

        old_head = head
        original = head
        if not head:
            return None
        head = Node(original.val)
        curr = head
        while original is not None:
            if original.next is not None:
                curr.next = Node(original.next.val)
            else:
                curr.next = None
            
            original = original.next
            curr = curr.next

        # up to this point all next pointers valid thus entire node structure exists
        # now must populate random pointers
        # must find out index of where each random node is pointing
        # this can be done via map
        # where we traverse original node strcutre and add index of each node to map
        # then we try to travers to randome node adn the index will match with hashmap
        # we will then apply this to th ecoppy
        # since number of nodes < 100 iterating through node list twice sits wihtin constant time

        curr = None
        ptr = head
        curr = old_head
        indexes_old = {}
        indexes_new = {}
        i = 0
        while curr is not None:
            indexes_old[curr] = i
            indexes_new[i] = ptr
            ptr = ptr.next
            curr = curr.next
            i+=1
        
        # entire map populated for both
        # now find index to where each random goes to and apply to copy
        curr = old_head
        ptr = head
        while curr is not None:
            if curr.random == None:
                ptr.random = None
            else: #has actual value
                rand_index = indexes_old[curr.random]
                ptr.random = indexes_new[rand_index] # will return node of that index
            curr = curr.next
            ptr = ptr.next



        
        return head

        