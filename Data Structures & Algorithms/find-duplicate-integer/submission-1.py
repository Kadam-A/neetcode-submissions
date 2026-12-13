class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # if there are n+1 intgers
        # and range is [1,n] inclusive that => at least one duplicate
        # and if we treat indexs as nodes and values as next node then
        # at least 2 nodes willl point to the same node this creates a cycle
        # this means we can use Floyd's slow fast pointer to find where that cycle exists

        # a slow pointer will move one indexes
        # fast poiunter will move two indexes
        # this will gurantee they will meet before fast hits a null bc sno null exists

        # in this case where the cycle is created adn 2 nodes point to the same node is where the repition eexists
        
        slow = 0
        fast = 0

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        
        slow2 = 0
        while True:
            slow = nums[slow]
            slow2 = nums[slow2]
            if slow == slow2:
                return slow
        
        
        return slow