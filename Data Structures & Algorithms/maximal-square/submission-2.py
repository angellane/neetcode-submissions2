class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:

        rows, cols = len(matrix), len(matrix[0])
        cache = {} #(r, c) - > max length for that position 

        def dfs(r, c):
            if r >= rows or c >= cols:
                return 0 #for that position there is no square that can be made

            if (r, c) not in cache:
                right = dfs(r, c + 1)
                down = dfs(r + 1, c)
                diag = dfs(r + 1, c + 1)

                cache[(r, c)] = 0
                if matrix[r][c] == '1':
                    cache[(r, c)] = 1 + min(right, down, diag)
            return cache[(r, c)]

        dfs(0, 0)
        return max(cache.values()) ** 2
        