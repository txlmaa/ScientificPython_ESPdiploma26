# ============================================================
# Author: Telma Contreras
# Exercise 3: Create a "wrapper class" for around numpy array for operations on matrices.
# You should be able to execute the following code:
#
# N=4
# matrix1=MyMatrix(N) #creates a square matrix
# matrix2=MyMatrix(N)
# print(matrix1.inverse())
# print(matrix1.determinant())
# print(matrix1.eigenvalues())
# print(matrix1+matrix2)
# print(matrix1*matrix2)
# ============================================================

import numpy as np

class Matrix:

    def __init__(self, N):
        self.matrix = np.random.rand(N, N)

    def __str__(self):
        return str(self.matrix)

    def inverse(self):
        return np.linalg.inv(self.matrix)

    def determinant(self):
        return np.linalg.det(self.matrix)

    def eigenvalues(self):
        return np.linalg.eigvals(self.matrix)

    def __add__(self, other):
        result = Matrix(len(self.matrix))
        result.matrix = self.matrix + other.matrix
        return result

    def __mul__(self, other):
        result = Matrix(len(self.matrix))
        result.matrix = self.matrix @ other.matrix
        return result

N = 4
matrix1 = Matrix(N)
matrix2 = Matrix(N)

print("\nInverse of matrix1:")
print(matrix1.inverse())

print("\nDeterminant of matrix1:")
print(matrix1.determinant())

print("\nEigenvalues of matrix1:")
print(matrix1.eigenvalues())

print("\nSum of matrix1 and matrix2:")
print(matrix1 + matrix2)

print("\nProduct of matrix1 and matrix2:")
print(matrix1 * matrix2)
