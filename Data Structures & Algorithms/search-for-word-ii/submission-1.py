class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        rows, cols = len(board), len(board[0])
        res = []
        path = set()

        def dfs(r, c, i):
            if i == len(word):
                return True
            if (r < 0 or c < 0 or r >= rows or c >= cols or word[i] != board[r][c] or (r, c) in path):
                return False
            board[r][c] = '*'

            
            res = dfs(r + 1, c, i + 1) or dfs(r - 1, c, i + 1) or dfs(r, c -1 , i + 1) or dfs(r, c + 1, i + 1)          
            board[r][c] = word[i]

            return res


        for word in words:
            flag = False
            for r in range(rows):
                if flag:
                    break
                for c in range(cols):
                    if board[r][c] != word[0]:
                        continue
                    if dfs(r, c, 0 ):
                        res.append(word)
                        flag = True
                        break
        return res