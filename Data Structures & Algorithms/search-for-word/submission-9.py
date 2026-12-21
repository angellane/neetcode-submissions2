class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        directions = [[1,0], [0,1], [-1,0], [0,-1]]
        visited = set()
        i = 0
        res = 0
        

        def dfs(r, c, i):
            if i == len(word):
                return True 
            if r < 0 or c < 0 or r >= rows or c >= cols or board[r][c] != word[i] or (r,c) in visited:
                return False
            
            visited.add((r,c))
            res = dfs(r + 1, c, i + 1) or dfs(r, c + 1, i + 1) or dfs(r - 1, c, i + 1) or dfs(r,  c- 1, i + 1)
            visited.remove((r, c))
            return res

        
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[i]:
                    if dfs(r, c, i): return True
        return False 
            
            
            

            
        