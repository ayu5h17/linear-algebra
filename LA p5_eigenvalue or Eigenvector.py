import numpy as np 
from scipy.linalg import eig

rows=int(input("Enter number of rows:"))
print("Enter matrix elements row by row seperated by space")

matrix=[]
for i in range(rows):
    row=list(map(int,input(f"Rows {i+1}:").split()))
    matrix.append(row)

A=np.array(matrix)
print(A)
eigenvalue,eigenvector=eig(A)
print(eigenvalue)
print(eigenvector)