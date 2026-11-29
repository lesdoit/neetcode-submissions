class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        m, n = len(matrix), len(matrix[0])

        topLeft = 1
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    if j != 0:
                        matrix[0][j] = 0
                    else:
                        topLeft = 0
        
        #print(f"matrix: {matrix}, topLeft: {topLeft}")
        for i in range(1, m):
            for j in range(1, n):
                if matrix[0][j] == 0 or matrix[i][0] == 0:
                    matrix[i][j] = 0
        
        # adjust the first row 
        for j in range(n):
            if matrix[0][0] == 0:
                matrix[0][j] = 0
        
        # adjust the first col 
        for i in range(m):
            if topLeft == 0:
                matrix[i][0] = 0
        