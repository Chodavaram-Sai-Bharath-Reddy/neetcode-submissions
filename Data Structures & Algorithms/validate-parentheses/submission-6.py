class Solution:
    def isValid(self, s: str) -> bool:

        bracs = { ')' : '(', '}' : '{', ']' : '[' }
        stack = []

        for i in s:
            if i in bracs:
                if stack and stack[-1] == bracs[i]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)
        return True if not stack else False