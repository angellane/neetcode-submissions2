class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        rows = len(matrix)
        cols = len(matrix[0])

        for i in range(rows):
            if matrix[i][0] < target < matrix[i + 1][-1]:
                theRow = matrix[i]

        for i in range(len(theRow)):
            return True if target in theRow else False

        