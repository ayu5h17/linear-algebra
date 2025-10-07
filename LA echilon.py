
import numpy as np
import sympy as sp

# Take matrix size input
rows = int(input("Enter number of rows: "))
print("Enter the matrix elements row by row (space separated):")
matrix = []
for i in range(rows):
    row = list(map(int, input(f"Row {i+1}: ").split(',')))
    matrix.append(row)

# Convert to Sympy Matrix
A = sp.Matrix(matrix)

# LU decomposition
_, U, _ = A.LUdecomposition()

print("\nOriginal Matrix A:")
sp.pprint(A)

print("\nRow Echelon Form (U Matrix):")
sp.pprint(U)
print("\nRank of Matrix A:", int(A.rank()))


