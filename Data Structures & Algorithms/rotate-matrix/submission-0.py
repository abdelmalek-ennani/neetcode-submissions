class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        ln = len(matrix)
        for i in range(ln):
            for j in range(i + 1, ln):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        
        for row in matrix:
            row.reverse()