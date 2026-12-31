class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP = 0
        bestP = prices[0]

        for sell in prices:
            maxP = max(maxP, sell - bestP)
            bestP = min(sell, bestP)
        return maxP
        