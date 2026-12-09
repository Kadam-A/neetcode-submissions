class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # our goal is to return max profit
        # this can be done but goign through
        # using left and right pointers where
        # left pointer starts at 0 and r = l+1
        # where the left pointer increase if vales of l<r
        # otherwise right poitner willl keep increasing
        # and for each interval from l and r we 
        # use max funciton to update possible highest profit
        # this way we keep left as low as possible
        # for eaach right

        l = 0
        r = l+1
        maxProfit = 0
        if len(prices) == 1:
            return maxProfit

        while l < r < len(prices):
            profit = prices[r] - prices[l]
            maxProfit = max(maxProfit,profit)
            if prices[l] > prices[r]:
                l = r
                r+=1
            else:
                r+=1
        
        return maxProfit
        