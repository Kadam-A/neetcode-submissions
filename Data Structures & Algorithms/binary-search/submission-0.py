class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # given sorted array we want to find a certain value, if not found we return -1
        # since its sorted in ascendiong order we can use standard binary search algorithm

        l = 0
        r = len(nums)-1

        while l <= r: # we do l <= r adn not < since we dont know if element is inside array this allows more thorough search
            mid = l + (r-l) // 2 # not needed in python but good practice
            print(mid)
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                l = mid+1
            else:
                r = mid-1

        
        return -1
        