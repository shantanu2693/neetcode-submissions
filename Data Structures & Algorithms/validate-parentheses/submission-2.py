class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mapping = {'(' : ')','{':'}','[':']'}

        l = len(s)
        if ((l%2) != 0):
            return False

        for i in range(l):
            if (s[i] in mapping.keys()):
                stack.append(s[i])
            elif (s[i] in mapping.values() and len(stack) != 0):
                if (mapping[stack[-1]] == s[i]):
                    stack.pop()
                else:
                    return False
            else:
                return False
        
        if (stack == []):
            return True
        else:
            return False

        
