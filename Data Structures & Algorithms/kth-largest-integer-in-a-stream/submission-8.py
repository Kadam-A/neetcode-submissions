class KthLargest:
    # i need my heap to always hold the k largest digits
    # this means everytime i add an element i need to remove the smallest
    # this way my heap alwyas has k elements 
    # how will i deal with returning the kth largest
    # while also removing the smallest at every go


    # if i use standard heap then i will remove the smallest at each pop
    # but that is the entire method

    # if we are given k: where k is = 3 for example
    # if we use minheap we will have the smallest value at the root
    # and if smallest is at root, that implies all other elemenets are larger
    # and if the are k elements that means it is the kth largest if we only have k elements

    # meaning at each add of an element we remove the smallest element and that will be the return value

    def __init__(self, k: int, nums: List[int]):
        heapq.heapify(nums)
        self.heap = nums
        self.k = k
        # must reduce nums until holds only k largest elements
        r = len(nums) - k
        for i in range(r):
            heapq.heappop(self.heap)
        

    def add(self, val: int) -> int:
        # O(logn) if done as one operation
        print('prev:',self.heap)
        print('input:',val)
        if len(self.heap) < self.k:
            heapq.heappush(self.heap,val)
            return self.heap[0]

        if self.heap[0] < val:
            heapq.heappop(self.heap)
            heapq.heappush(self.heap,val)
            print(self.heap)
            print('val>root',self.heap[0])
            return self.heap[0]
        else:# val < root
            # t = heapq.heappop(self.heap)
            # heapq.heappush(self.heap,val)
            print(self.heap)
            print('val<root',self.heap[0])
            return self.heap[0]

        
        
