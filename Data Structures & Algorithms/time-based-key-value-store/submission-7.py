class TimeMap:

    def __init__(self):
        self.hist = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hist[key].append((value,timestamp))

        

    def get(self, key: str, timestamp: int) -> str:
        #'alice' = (happy,1),(sad,3)
        # binary search on 2nd element in each tuple
        # print('key:',key,' tmstmp:',timestamp,'vals',self.hist)
        if len(self.hist[key]) == 0:
            return ""
        
        pairs = self.hist[key]
        l = 0
        r = len(pairs)

        while l < r: #boundary type problem
            mid = l + (r-l) // 2
            # print(l,r,pairs[mid])
            if pairs[mid][1] <= timestamp:
                l = mid+1 #want to find first invalid time
            else:
                r = mid # this could already be first invalid time thus we keep it
            # print(l,r,pairs[mid])

        if pairs[l-1][1] > timestamp:
            return "" 
        return pairs[l-1][0]
            
        
        
