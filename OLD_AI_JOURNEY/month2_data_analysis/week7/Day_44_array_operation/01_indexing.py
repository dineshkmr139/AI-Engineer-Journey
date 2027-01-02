import numpy as np

arr = np.array([1,2,3,4,5,6,7])

arr2 = np.array([
    [1,2,3,4],
    [5,6,7,8]
])

print("1-D Array indexing : ",arr[2])
print("2-D Array indexing : ",arr2[1][2])
print("\nArray Slicing:")
print(arr[1:4])
print(arr[:5])
print(arr[4:])
print(arr[::-1])
# Arithmetic Operations
# suppose there are two 1D arrays
a = np.array([1,2,3])
b = np.array([4,5,6])
print(a + b, b - a)  # kind of summion os the indexes
# Scalar Operation
arr = np.array([1,2,3])

print(arr + 10)




