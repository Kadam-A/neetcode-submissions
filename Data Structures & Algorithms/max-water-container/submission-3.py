class Solution:
    def maxArea(self, heights: List[int]) -> int:

        # goal is to get max possible water held thus no memory needed
        # min(height btwn 2 polls ) is heigh
        # distance betwn polls is the width
        # water contained w * h
        # max water contained is water = max(water,w*h)     

        l,r = 0, len(heights)-1
        max_water = 0
        while l < r:
            left,right = heights[l], heights[r] 
            h = min(heights[l], heights[r])  
            w = r - l
            max_water = max(max_water,w*h)

            if left < right:
                l+=1
            else:
                r-=1

        return max_water
