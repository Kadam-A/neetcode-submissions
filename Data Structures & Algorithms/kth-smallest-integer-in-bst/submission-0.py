# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # seems like a boundary binary search problem

        # what does kth smallest imply?
        # can you find exact value or will it exist above a bound?
        # given root = [2,1,3], k = 1
        # ask for the smallest term.
        # this is done via always goign left until you cant

        # root = [4,3,5,2,null], k = 4
        # for this they are asking for 4th smallest =>
        # 1 bigger than smallest, and 1 bigger then that then again until
        # we reach kth-1 bigger than smallest
        # lets say we find smallest = 2,
        # then what is next smallest? 3 how do we get to 3 from 2
        # do we need to keep track or is it possible to find a value wihtout
        # any knowledge of others? or msut we have lsit of all elements in order, then pic the kth smallest
        # th emain issue is we dont know where an element will exist
        # we dne kjnow when we will reach the kth bbiggest wihtout seening
        # other elements first
        # even if we reach kth smallest fast hwo do we actuallly knwo its k smallest 
        # brute force approach go through entire tree dfs tand add all elements to a set, then sort the set then return kth largest element
        # O(n) dfs traversal + O(logn) sort thus O(nlogn) an dspace O(n)
        # but this doesn ttak eadvangtage of bst 
        # what does bst give me that allows me to bypass some of these steps
        
        # in some sense the bst tree is like an array that is sorted
        # so by extension we shoudlnt have to sort anything
        # how woudl i find this asnwer if i were given a normal sorted array
        # and i had to use bianry ssearch
        # 2 3 4 5
        # find nth smallest
        # woudl be simple bcs i coudl jsut index into array
        # maybe i use the bst to create a sorted array in n time?
        # then just index the position using inorder traversal
        # this alwasy us to create sorted array

        self.values = []
        
        def dfs(root: Optional[TreeNode]):
            if not root:
                return 0
            dfs(root.left)
            self.values.append(root.val)
            dfs(root.right)
        dfs(root)
        # now we have ordered array
        # use k to find kth eleemtn from right -1
        return self.values[k-1]
            



