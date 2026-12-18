class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        seen = {}
        for num in nums:
            seen[num] = 1 + seen.get(num, 0)

        bucket = [[] for _ in range(len(nums)+1)]
        
        for key, value in seen.items():
            bucket[value].append(key)

        res = []
        for i in range(len(bucket)-1, -1, -1):
            for x in bucket[i]:
                res.append(x)
                if len(res) == k:
                    return res


