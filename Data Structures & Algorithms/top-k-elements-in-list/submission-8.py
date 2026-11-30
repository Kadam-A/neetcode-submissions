class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        # create hashmap to hold freqencies of each number
        counts = defaultdict(int)

        for num in nums:
            counts[num]+=1
        
        #now create buckets for each possible freuency
        # max possible freuqency is length of list
        freq_map = [[] for i in range(len(nums))]
        for value,freq in counts.items():
            freq_map[freq-1].append(value)

        output = []
        for i in range(len(nums)-1,-1,-1):
            # print(i)
            if k == 0:
                return output
            # print('freq_map i=:',i," ",freq_map[i])
            for val in freq_map[i]:
                output.append(val)
                k-=1
        
        return output

