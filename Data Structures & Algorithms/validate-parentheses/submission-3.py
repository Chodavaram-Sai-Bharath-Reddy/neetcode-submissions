class Solution:
    def isValid(self, s: str) -> bool:

        brac = { ')' : '(', ']' : '[', '}' : '{'}
        stack = []

        for i in s:
            if not i in brac:
                stack.append(i)
            elif stack and (i in brac.keys()) and (brac[i] == stack[-1]):
                stack.pop()
            else:
                return False
        return True if not stack else False
        