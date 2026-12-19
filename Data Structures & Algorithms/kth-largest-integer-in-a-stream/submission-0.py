import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        heapq.heapify(nums)
        self.heap = nums
        self.k = k
        print(self.k)
        

    def add(self, val: int) -> int:
        print('add:',val)
        heapq.heappush(self.heap,val)
        res = heapq.nlargest(self.k,self.heap)[-1]
        print(res)

        print('return:',res)
        return res
