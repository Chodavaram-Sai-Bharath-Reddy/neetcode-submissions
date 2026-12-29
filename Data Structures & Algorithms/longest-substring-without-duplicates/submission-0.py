class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ss = set()
        left = 0
        best = 0

        for r, v in enumerate(s):

            while v in ss:
                ss.remove(s[left])
                left+=1
            ss.add(v)
            best = max(best, r - left + 1)
        return best