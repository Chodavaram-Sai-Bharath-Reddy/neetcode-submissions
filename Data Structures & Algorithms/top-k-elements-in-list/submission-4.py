class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        seen = {}
        for num in nums:
            seen[num] = 1 + seen.get(num, 0)

        bucket = []
        
        for key, value in seen.items():
            bucket.append([value, key])
        bucket.sort()

        res = []
        while len(res) < k:
            res.append(bucket.pop()[1])
        return res


