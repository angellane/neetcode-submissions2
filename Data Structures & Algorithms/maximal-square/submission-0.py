class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:

        #a square is valid if the right, bottom and diag are also 1.
        rows, cols = len(matrix), len(matrix[0])
        cache = {} #we map (r, c) to the max length that can be achieved for that square
        def dfs(r, c):
            if r >= rows or c >= cols:
                return 0 
            
            if (r, c) not in cache:
                down = dfs(r + 1, c)
                right = dfs(r, c + 1)
                diag = dfs(r + 1, c + 1)
                
                cache[(r, c)] = 0
                if matrix[r][c] == '1':
                    cache[(r, c)] = 1 + min(down, right, diag)
            #this covers the 3 cases we mentioned above
            return cache[(r, c)]


        dfs(0, 0)
        return max(cache.values()) * max(cache.values())
        