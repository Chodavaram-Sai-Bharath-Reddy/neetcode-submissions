class Solution:
    def maxArea(self, heights: List[int]) -> int:
        start = 0
        end = len(heights) -1
        maxCapacity = 0

        while (start<end):

            capacity = (end - start) * (heights[start] if heights[start] < heights[end] else heights[end])

            maxCapacity = max(maxCapacity, capacity)

            if heights[start] > heights[end]:
                end-=1
            else:
                start+=1
        return maxCapacity
        