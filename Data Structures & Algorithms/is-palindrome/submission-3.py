class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_non_alnum = ''.join(c for c in s if c.isalnum()) 
        s_lower = s_non_alnum.lower()

        for i in range(len(s_lower)):
            if (s_lower[i] == s_lower[len(s_lower) - i - 1]):
                continue
            else:
                return False

        return True