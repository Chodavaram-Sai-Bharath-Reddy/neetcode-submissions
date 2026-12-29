class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP = 0
        lo = prices[0]

        for p in prices:
            if p < lo:
                lo = p
            if p - lo > maxP:
                maxP = p-lo
        return maxP
        