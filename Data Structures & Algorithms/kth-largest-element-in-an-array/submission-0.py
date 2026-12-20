class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        #kth largest
        # we can take elements add them to heap then pop until we reach kth biggest
        # add them into heap in negative value sinc eptyhon onlly hadles minheaps

        heap = [-x for x in nums]
        heapq.heapify(heap)
        for i in range(k-1):
            heapq.heappop(heap)
        return -heapq.heappop(heap)
        