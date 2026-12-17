class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        a = {}
        b = {}

        for s1, t1 in zip(s, t):
            a[s1] = 1 + a.get(s1, 0)
            b[t1] = 1 + b.get(t1, 0)
        return a == b

            
            



        