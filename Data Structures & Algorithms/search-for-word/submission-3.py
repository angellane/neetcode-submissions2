class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        directions = [[1,0],[0,1],[-1,0],[0,-1]]
        i = 0 
        def dfs(r, c, i):
            if i == len(word):
                return True 
            if r < 0 or c < 0 or r >= rows or c >= cols or board[r][c] == '@' or board[r][c] != word[i]:
                return False
            
            temp = board[r][c]
            board[r][c] = '@'

            
            for dr, dc in directions:
                if dfs(r + dr, c + dc, i + 1):
                    return True
            board[r][c] = temp
            return False
                
            
            
            #we have found the first letter, then we want to say something like word[i + 1] or something to kick off to the next letter in the word. then continue until our said string is == the word 
            #would we need to pass in the current string at all or even account for it since when we find c we just want to see if in any direction there is an A
            #Then continue until i + 1 does not exist?
            #Then we can return true as we have found our string 
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0]:
                    if dfs(r, c, i):
                        return True
                
        return False
        