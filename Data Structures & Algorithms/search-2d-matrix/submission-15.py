class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        rows = len(matrix)
        cols = len(matrix[0])

        for i in range(rows - 1):
            if matrix[i][0] <= target < matrix[i + 1][0]:
                return target in matrix[i]

        return target in matrix[-1]

        