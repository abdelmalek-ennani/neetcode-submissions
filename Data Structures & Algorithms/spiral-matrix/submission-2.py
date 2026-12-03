class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:

        result = []

        top = 0
        bottom = len(matrix) - 1

        left = 0
        right = len(matrix[0]) - 1

        while top <= bottom and left <= right:

            # left to right
            for i in range(left, right + 1):
               result.append(matrix[top][i])
            top += 1 

            # top to  bottom
            for i in range(top, bottom +1):
                result.append(matrix[i][right])
            right -= 1

            # left to right
            if top <= bottom:
                for j in range(right, left - 1, -1):
                    result.append(matrix[bottom][j])
                bottom -= 1
            
            # Bottom -> Top
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    result.append(matrix[i][left])
                left += 1
        
        return result


