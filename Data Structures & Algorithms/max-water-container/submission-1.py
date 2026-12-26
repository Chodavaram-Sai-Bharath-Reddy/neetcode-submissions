class Solution:
    def maxArea(self, heights: List[int]) -> int:

        start = 0
        end = len(heights)-1
        maxValue = 0
        while(start != end):
            capacity = min(heights[start], heights[end]) * (end-start)

            if capacity > maxValue:
                maxValue = capacity

            if heights[start]>heights[end]:
                end-=1
            else:
                start+=1
        return maxValue
        