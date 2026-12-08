class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l,r = 0,0
        count_set = set()
        res = 0

        for r in range(len(s)):
            while (s[r] in count_set):
                count_set.remove(s[l])
                l += 1
            count_set.add(s[r])
            res = max(res,r-l+1)
        
        return res