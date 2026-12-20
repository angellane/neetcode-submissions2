class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        rows, cols = len(grid), len(grid[0])
        r, c = 0, 0
        fresh = 0
        minutes = 0
        directions = [[1,0], [0, 1], [-1, 0], [0, -1]]
        q = deque()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    q.append((r, c))
                if grid[r][c] == 1:
                    fresh += 1
        while q and fresh > 0:
            
            for i in range(len(q)):
                r, c = q.popleft()
                
                if grid[r][c] == 2:
                    for dr, dc in directions:
                        nr, nc = r + dr, c + dc
                        
                        if nr >= rows or nc >= cols or nr < 0 or nc < 0:
                            continue 
                        if grid[nr][nc] == 1:
                            grid[nr][nc] = 2
                            fresh -= 1
                            q.append((nr, nc))
                    
            
            minutes += 1


        return minutes if fresh == 0 else -1
                
        