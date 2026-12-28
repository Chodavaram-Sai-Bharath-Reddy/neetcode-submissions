class Solution:
    def isValid(self, s: str) -> bool:

        stack = []
        brac = { ')' : '(', '}' : '{', ']': '['}

        for i in s:

            if i in brac:
                if stack and stack[-1] == brac[i]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)
        return True if not stack else False