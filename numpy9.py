import numpy as np

a = np.array([[1, 2],
              [3, 4]])

b = np.array([[5, 6],
              [7, 8]])

print("Addition:")
print(a + b)

print("Matrix Multiplication:")
print(np.dot(a, b))

print("Transpose:")
print(a.T)