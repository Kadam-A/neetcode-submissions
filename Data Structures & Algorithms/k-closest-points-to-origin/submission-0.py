class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        # so we are given a list of points on a 2d plane
        # and they want us to return the k-closest points to the origin

        # what we can do is create a priority queue
        # where it is a tuple where [distance from origin, position]
        # then we will add them to minheap (priority queue untill all elements are added)
        # then we will pop of top k values and return as a list
        heap = []
        for x,y in points:
            dist = math.sqrt((x - 0)**2 + (y - 0)**2)
            heapq.heappush(heap,(dist,x,y))
        
        return [heapq.heappop(heap)[1:] for _ in range(k)]

        