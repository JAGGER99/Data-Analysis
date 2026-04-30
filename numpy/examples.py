import numpy as np


print("NUMPY EXAMPLES")

arr = np.array([1, 2, 3, 4, 5])
print("Original array:", arr)
print("Add 10:", arr + 10)
print("Squared:", arr ** 2)

matrix = np.arange(1, 13).reshape(3, 4)
print("\nMatrix:\n", matrix)
print("Shape:", matrix.shape)
print("First row:", matrix[0, :])
print("Second column:", matrix[:, 1])

row_sums = np.sum(matrix, axis=1)
col_sums = np.sum(matrix, axis=0)
print("Row sums:", row_sums)
print("Column sums:", col_sums)

filtered = arr[arr > arr.mean()]
print("\nValues above the mean:", filtered)

offsets = np.array([100, 200, 300, 400])
print("\nBroadcasted addition:\n", matrix + offsets)

rng = np.random.default_rng(42)
random_scores = rng.normal(loc=75, scale=10, size=8)
print("\nRandom scores:", np.round(random_scores, 2))
print("Mean:", round(random_scores.mean(), 2))
print("Standard deviation:", round(random_scores.std(), 2))

A = np.array([[1, 2], [3, 4]])
B = np.array([[2, 0], [1, 2]])
print("\nMatrix multiplication:\n", A @ B)
print("Determinant of A:", round(np.linalg.det(A), 2))
