class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # l: buy day, r: sell day
        # if prices[l] < prices[r], update max, update l
        # otherwise, new buying price found

        l = 0
        r = 1
        maxSoFar = 0

        while r < len(prices):
            if prices[l] < prices[r]:
                maxSoFar = max(maxSoFar, prices[r] - prices[l])
                r += 1
            else:
                l = r
                r += 1
        

        return maxSoFar