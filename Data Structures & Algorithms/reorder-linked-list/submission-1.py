# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        # [0, n-1, 1, n-2, 2, n-3, ...] 

        # this example give me a pretty big hint on my possible approach'
        # so id use 2 pointers where a is the first half of linked list
        # and 2nd pointer would be the 2nd half start from the end n-1

        # 2 things need to occur:
        # I need to know where to put the n-i nodes relative to i nodes
        # I need to preverve the order of the i, i+1, i+2 while having the other nodes overlap in reversin g
        #order

        # relationship between 2 nodes:
        # given order of nodes [i,i+1,i+2,...n-2,n-1,n]
        # since starts at i = 0
        # for every i'th node the node before it will be node n-i, 
        # how to maintain order of nodes and not lose connects have 2 temp nodes hold next occrection for each

        # method will use 2 pointers slow and a fast, where fast is 2x faster than slow.
        # when fast pointer reaches null, slow pointer will be at middle of nodes
        # then from slow - fast we will reverse the node connections
        # could do it in place or use a stack (stack will take memory)
        
        # now both parts of linkedlist are ready we will create a new head element
        # have 2 temp nodes ready for next connection

        # head = node 0 always
        # then set temp1 to n-2
        # and temp2 to i=1
        # then connect head/curr.next to n-1(i=1)
        # then we repeat this but now connecting node i=1 to node while preserving next node in natural order


        slow = head
        fast = head

        while fast is not None and fast.next is not None:
            # print('not in stakc: ', slow.val)
            slow = slow.next
            fast = fast.next.next
        # slow is now at midpoint of nodes and fast at end

        stack = []
        while slow is not None:
            # print(slow.val)
            stack.append(slow)
            slow = slow.next

        # now we have stack of reverse order of 2nd half of nodes

        #head = head so ill just keep that

        curr = head
        # for n in stack:
        #     print('stack:',n.val)
        while curr is not None and stack:
            # if i%2 != 0: # odd index turn connect off stack
            #     nextA = curr.next
            #     nextB = stack.pop()

            #     curr.next = nextB
            #     curr = curr.next
            # else:
            #     curr.next = nextA
            #     curr = curr.next
            #     # nextA = nextA.next
            # i+=1
            # print('prev position', curr.val)
            nextA = curr.next
            # print('nextA val:',nextA.val)
            stack_val = stack.pop()
            if stack_val == curr:
                break
            curr.next = stack_val
            curr = curr.next
            
            # print('moving to pop:',curr.val)
            # print('size of stack:',len(stack))
            curr.next = nextA
            curr = curr.next
            # print('moving nextA',curr.val)
            # print("#="*10)
        
        curr.next = None
        

        
        return None







        