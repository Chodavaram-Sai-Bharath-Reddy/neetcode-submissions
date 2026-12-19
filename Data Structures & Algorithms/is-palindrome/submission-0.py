class Solution:
    def isPalindrome(self, s: str) -> bool:
        start = 0;
        end = len(s) -1;

        for i in range(len(s)-1):
            if s[start].isalnum(): 
                if s[end].isalnum():
                    if s[start].lower() != s[end].lower():
                        return False
                    else:
                        start += 1
                        end -= 1
                else:
                    end -= 1
            else:
                start +=1
        return True