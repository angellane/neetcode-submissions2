class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #I want to be able to check if the target is > then a row and less than the next row then we should explore that row, Then within the row itself we could perform binary search in order to reach the target? Then when some [r][c] == target we can return True else False
        rows, cols = len(matrix), len(matrix[0])
        #matrix[r][c] is a point in the matrix 

        i = 0
        while i <rows:
            if matrix[i][0] <= target <= matrix[i][-1]:
                #we explore matrix[i]
                l, r = 0, len(matrix[i]) - 1
                while l <= r:
                    
                    m = (l + r - 1) // 2
                    if matrix[i][m] < target:
                        l = m + 1
                    elif matrix[i][m] > target:
                        r = m - 1
                    else:
                        return True
                                        
            i += 1
        return False
                
            
        