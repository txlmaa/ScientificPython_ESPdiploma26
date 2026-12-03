# ============================================================
# Author: Telma Contreras
# Exercise 3: Compare matrix statistics with NumPy and Pandas.
# ============================================================

import numpy as np
import pandas as pd

matrix = np.random.rand(4, 4)

np.savetxt("random_matrix.csv", matrix, delimiter=",")

array = np.loadtxt("random_matrix.csv", delimiter=",")

print("NumPy statistics:")
print("Mean:", np.mean(array))
print("Median:", np.median(array))
print("Minimum:", np.min(array))
print("Maximum:", np.max(array))

df = pd.read_csv("random_matrix.csv", header=None)

print("\nPandas statistics:")
print("Mean:", df.mean(axis=None))
print("Median:", df.median(axis=None))
print("Minimum:", df.min(axis=None))
print("Maximum:", df.max(axis=None))
