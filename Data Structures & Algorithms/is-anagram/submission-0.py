class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        seen = {}

        for a, b in zip(s, t):
            if (a in seen.keys()):
                seen[a] += 1
            else:
                seen[a] = 1

            if (b in seen.keys()):
                seen[b] -=1
            else:
                seen[b] = -1
            
        for i in seen.values():
            if i != 0:
                return False
        return True
            



        