class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        rows = len(matrix)
        cols = len(matrix[0])

        first_row_zero = False
        first_col_zero = False

        # Check if the first row contains zero
        for col in range(cols):
            if matrix[0][col] == 0:
                first_row_zero = True

        # Check if the first column contains zero
        for row in range(rows):
            if matrix[row][0] == 0:
                first_col_zero = True

        # Use first row and first column as markers
        for row in range(1, rows):
            for col in range(1, cols):
                if matrix[row][col] == 0:
                    matrix[row][0] = 0
                    matrix[0][col] = 0

        # Zero cells based on the markers
        for row in range(1, rows):
            for col in range(1, cols):
                if matrix[row][0] == 0 or matrix[0][col] == 0:
                    matrix[row][col] = 0

        # Zero the first row if required
        if first_row_zero:
            for col in range(cols):
                matrix[0][col] = 0

        # Zero the first column if required
        if first_col_zero:
            for row in range(rows):
                matrix[row][0] = 0