class Solution:
    def maxArea(self, heights: List[int]) -> int:
        start = 0;
        end = len(heights)-1
        maxUnits = 0

        for i in range(end):
            if start != end:
                units = min(heights[start], heights[end]) * (end - start)
                if units > maxUnits:
                    maxUnits = units;
                if heights[start] < heights[end]:
                    start += 1
                else:
                    end -= 1

        return maxUnits;   
                
        