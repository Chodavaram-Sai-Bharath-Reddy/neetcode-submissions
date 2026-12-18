from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        arr = sorted(freq.items(), key=lambda x: x[1], reverse=True)
        return [a for a, b in arr[:k]]
        