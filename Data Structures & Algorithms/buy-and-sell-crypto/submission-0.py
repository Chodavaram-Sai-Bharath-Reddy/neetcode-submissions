class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP = 0
        minBest = prices[0]

        for p in prices:
            maxP = max(maxP, p-minBest)
            minBest = min(minBest, p)
        return maxP
        