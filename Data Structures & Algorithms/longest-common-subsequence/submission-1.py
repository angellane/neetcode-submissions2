class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        cache = {}
        def dfs(l, r):
            if l == len(text1) or r == len(text2):
                return 0 
            
            if (l, r) in cache:
                return cache[(l, r)]

            if text1[l] == text2[r]:
                res =  1 + dfs(l+ 1, r + 1)

            elif text1[l] != text2[r]:
                temp = dfs(l + 1, r)
                temp2 = dfs(l, r + 1)
                res =  max(temp, temp2)

            cache[(l, r)] = res
            return res

            

        return dfs(0,0)
            

       

        