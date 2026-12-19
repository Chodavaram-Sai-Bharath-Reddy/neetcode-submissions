class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        start = 0
        end = len(numbers)-1

        for i in range(end):
            if start != end:
                add = numbers[start] + numbers[end]
                if add == target:
                    return [start+1, end+1]
                elif add > target:
                    end -= 1
                else:
                    start += 1
        