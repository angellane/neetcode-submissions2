class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = []
        for i in range(len(s)):
            cur = 0
            for j in range(i, len(s)):
                if s[i] == s[j]:
                   res = max(len(res), cur) 
                
        return len(res)


        