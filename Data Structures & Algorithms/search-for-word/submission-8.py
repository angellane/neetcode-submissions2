class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        #first find the first letter of the word we want, then we need to run dfs adding to the index to see if the next character appears around the character, repeat until we find something that is == length of the word and identical then we can return true 

        rows, cols = len(board), len(board[0])
        directions = [[1,0], [0, 1], [-1,0], [0, -1]]
        i = 0
        seen = set()
        def dfs(r, c, i):
            if i == len(word):
                return True
            if r < 0 or c < 0 or r >= rows or c >= cols or board[r][c] != word[i] or (r, c) in seen:
                return False

            #temp = board[r][c]
            #board[r][c] = '@' #this just marks it as visited indirectly
            seen.add((r, c))
            for dr, dc in directions:
                if dfs(r + dr, c + dc, i + 1):
                    return True
            #board[r][c] = temp
            seen.remove((r, c))
            return False


        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0]:
                    if dfs(r, c, i):
                        return True
        
        return False

            

            
        