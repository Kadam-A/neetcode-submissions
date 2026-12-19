class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # for this problem we shoudl use a heap since we will be doing a lot of inserting and 
        # removing from the largest elements a heap si most efficient wiht O(logn) for each call

        # heapq has no max heap so we negate all values and insert all elements into list
        # im not sure if its necassary to have an index for each stone so i will not use it
        # while size of heap > 1: we continuously pop top 2 stone smash them then iether return
        # it to heap or jus sontinue to next iteration

        stones = [-x for x in stones]
        heapq.heapify(stones)
        
        while len(stones) > 1:
            # y >= x
            y = -heapq.heappop(stones)
            x = -heapq.heappop(stones)
            if x == y:
                # both destroyed
                pass
            if x < y:
                # stone x destroyed
                y = y - x
                heapq.heappush(stones,-y)
        
        if stones:
            return -stones[0]
        else:
            return 0

        