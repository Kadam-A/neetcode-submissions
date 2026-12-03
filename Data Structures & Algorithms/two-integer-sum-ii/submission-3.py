class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l,r = 0,len(numbers)-1

        while l < r:
            left,right = numbers[l],numbers[r]
            value = left+right
            if value == target:
                return [l+1,r+1]
            
            if value > target:
                r-=1
                continue
            
            if value < target:
                l+=1
                continue

        return []


        