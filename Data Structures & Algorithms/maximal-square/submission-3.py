class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:

        #find a 1, the recursively explore the options around it, seeing if something forms a square, we can say something like
        rows, cols = len(matrix), len(matrix[0])
        cache = {}

        def dfs(r, c):
            if r >= rows or c >= cols:
                return 0 
            
            if (r, c) not in cache:
                down = dfs(r + 1, c)
                right = dfs(r, c + 1)
                diag = dfs(r + 1, c + 1)

                cache[(r, c)] = 0
                if matrix[r][c] == '1':
                    cache[(r,c)] = 1 + min(down, diag, right)
                
            return cache[(r, c)]

        dfs(0, 0)

        return max(cache.values()) ** 2
