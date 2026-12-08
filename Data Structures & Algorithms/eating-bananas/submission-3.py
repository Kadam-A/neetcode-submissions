class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # we want to choose min k s.t all bananas eaten in time h
        # we can do a binary search on range of possible k values
        # this allows us to reduce search time/space
        # we can do a boundary binary search on k, where k [1;max(piles)]
        # then we use piles as valid criteria if h statisfied with k we ocntinue until we get min k.

        def valid_k(k):
            time = 0
            for p in piles:
                time += math.ceil(p/k)
                if time > h:
                    return False
            return True

        min_k = 0
        
        l = 1
        r = max(piles)+1

        while l < r: #boundary binary search
            mid = l + (r-l)//2
            if valid_k(mid):
                r = mid
            else:
                l = mid+1
        min_k = l

        return min_k
        