import numpy as np

a = np.array([10, 15, 20, 25, 30, 35])

print("Even Numbers:")
print(a[a % 2 == 0])

print("Odd Numbers:")
print(a[a % 2 != 0])